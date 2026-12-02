// Kapak taslakları (1920×1080'de çizilir, 1280×720'ye küçültülür). Kapak sistemi: yazı sol üstte Bebas fildişi, figür sağda,
// tek vurgu kelimesi görüntüdeki tek renkli nesnenin renginde. Süre rozeti bölgesi (1920 ölçeğinde x 1440–1875, y 830–1035) düz ve boş.
// ?kapak=A:yazili | A:yazisiz | B:yazili | B:yazisiz
'use strict';
const KAPAK = { fs: 300, x: 78, y1: 318, y2: 612 };
function kapakYazi(ctx, l1, l2, acc, accLine) {
  ctx.save(); baseView(ctx);
  ctx.font = `400 ${KAPAK.fs}px "Bebas Neue"`; ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic';
  ctx.shadowColor = 'rgba(20,8,4,.7)'; ctx.shadowBlur = 28; ctx.shadowOffsetY = 4;
  ctx.fillStyle = accLine === 1 ? acc : '#F3EAD7'; ctx.fillText(l1, KAPAK.x, KAPAK.y1);
  ctx.fillStyle = accLine === 2 ? acc : '#F3EAD7'; ctx.fillText(l2, KAPAK.x, KAPAK.y2);
  window.KAPAK_OLCU = { w1: ctx.measureText(l1).width, w2: ctx.measureText(l2).width, cap: ctx.measureText('K').actualBoundingBoxAscent };
  ctx.restore();
}
function textRight(l1, l2) { const c = makeCanvas(10, 10).getContext('2d'); c.font = `400 ${KAPAK.fs}px "Bebas Neue"`; return KAPAK.x + Math.max(c.measureText(l1).width, c.measureText(l2).width); }

// ---- A: "ZORBAYI O / YETİŞTİRDİ": Seneca'nın eli çocuğun omzunda; çocuğun duvardaki gölgesi defne taçlı yetişkin (vurgu: altın defne) ----
function kapakA(ctx, yazili) {
  baseView(ctx);
  const DADO = 812; // alt bant rozet bölgesinin (y ≥ 829) üstünden başlar; okra çizgisi rozetin dışında
  // duvar: tümüyle Pompei kırmızısı pano (okra ve krem aralık yok: altın defneyle yarışmasın), ince krem çerçeve, siyah alt bant
  brushRect(ctx, -20, -20, 1960, DADO + 20, '#A63A2B', 901, { dens: .7 });
  frameLines(ctx, 30, 40, 1860, DADO - 40, 0, '#B98466', 3, 903); // çerçeve kısık: en parlak nokta defne kalsın
  frameLines(ctx, 30, 40, 1860, DADO - 40, 12, FR.redD, 2, 905);
  brushRect(ctx, -20, DADO, 1960, 300, FR.black, 907, { dens: .5 });
  brushLine(ctx, [-20, DADO + 7], [1940, DADO + 7], '#8E6A3A', 4, 908);
  // sıcak ışık soldan, alçaktan
  ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 700, 900, 1100, 'rgba(255,214,160,.55)'); ctx.restore();
  // gölge: çocuğun büyütülmüş gölgesi, yetişkin Neron (toga), çene havada; duvarda sağ üstte
  const sG = 8.0, gx = 1640;
  const fG = { x: gx, y: DADO - 48 * sG + 30, s: sG, dir: -1, lk: { ...LK_NER_A },
    p: { torso: -.07, neck: -.08, head: -.2, shN: .28, elN: .45, shF: .05, elF: .3, handN: 'flat', handF: 'flat', ankN: 0, ankF: 0 },
    ik: { fN: [gx - 14, DADO + 27, 0], fF: [gx + 14, DADO + 27, 0] } };
  castShadow(ctx, fG, { a: .62, col: '#2E0A06', blur: 1.5 });
  { const { J, M } = joints(ctx, fG); laurel(ctx, J, M, 1, { p: 1, k: 1.8 }); }
  // figürler: Seneca (yaşlı, ayakta, sola bakar) arkada; çocuk önünde sola bakar; Seneca'nın eli çocuğun omzunda (yukarıda değil)
  const tr = textRight('ZORBAYI O', 'YETİŞTİRDİ');
  const sS = 8.6, xs = Math.max(1290, tr + 70), FL = 1250;
  const fB = { x: xs - 250, y: FL - 48 * sS * .74 + 4, s: sS * .74, dir: -1, sty: STY_FR, lk: LK_NER_C, seed: 41, still: true,
    p: { torso: -.02, neck: .0, head: -.06, shN: .1, elN: .3, shF: .05, elF: .25, handN: 'flat', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true },
    ik: { fN: [xs - 266, FL - 3, 0], fF: [xs - 238, FL - 3, 0] } };
  const fS = { x: xs, y: FL - 48 * sS + 4, s: sS, dir: -1, sty: STY_FR, lk: LK_SEN, seed: 7, still: true,
    p: { torso: .06, neck: .1, head: .16, handN: 'flat', handF: 'flat', shF: .05, elF: .3, ankN: 0, ankF: 0, mouthFlat: true },
    ik: { fN: [xs - 14, FL - 3, 0], fF: [xs + 14, FL - 3, 0] } };
  const jb = joints(ctx, fB), shB = jointPt(ctx, jb.M, add(jb.J.shoulder, [-1.0, -.2]));
  fS.ik.hN = [shB[0] + 4, shB[1] + 2];
  figure(ctx, fS); figure(ctx, fB);
  // elin parmakları omzun üstünde (çocuğun omzunun önüne değil): eli çocuktan sonra yeniden çiz
  { const { J, M } = joints(ctx, fS); void J; void M; }
  // rozet köşesi düz: siyah bant zaten düz; ek kararma yok
  post(ctx, 0, {});
  if (yazili) kapakYazi(ctx, 'ZORBAYI O', 'YETİŞTİRDİ', FR.gold, 1);
}

// ---- B: "YOKSULLUĞU / ÖĞÜTLEDİ": sonu görünmeyen aynı masalar dizisi (fildişi ayaklar); öndeki masada Seneca yazar (vurgu: kehribar masa) ----
function tableAt(ctx, x, y, k, top, leg, edge) { // y: masa üstü merkezi; k: ölçek (perspektif). Yuvarlak limon ağacı masa, üç fildişi ayak (yandan iki görünür + biri ortada)
  const R = 120 * k, ry = 42 * k, L = 150 * k;
  ctx.fillStyle = leg;
  for (const [dx, dy] of [[-.62, .25], [.62, .25], [0, .7]]) { const lx = x + dx * R, ly = y + dy * ry; ctx.beginPath(); ctx.moveTo(lx - 7 * k, ly); ctx.quadraticCurveTo(lx - 14 * k, ly + L * .5, lx - 4 * k, ly + L); ctx.lineTo(lx + 8 * k, ly + L); ctx.quadraticCurveTo(lx + 2 * k, ly + L * .5, lx + 7 * k, ly); ctx.fill(); }
  ctx.fillStyle = edge; ctx.beginPath(); ctx.ellipse(x, y + 10 * k, R, ry, 0, 0, TAU); ctx.fill();
  ctx.fillStyle = top; ctx.beginPath(); ctx.ellipse(x, y, R, ry, 0, 0, TAU); ctx.fill();
}
function kapakB(ctx, yazili) {
  baseView(ctx);
  // salon: arkası (sol üst) karanlık kırmızı duvar ve derinlik; zemin açık mozaikten uzakta kararır
  const VX = 300, VY = 150;
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#3A1510'); g.addColorStop(.35, '#5E2A1E'); g.addColorStop(1, '#B49870');
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  // zemin perspektifi: VX,VY kaçış noktası; derinlik z (1 yakın .. büyük uzak)
  const P = (X, Z) => [VX + (X) / Z, VY + 900 / Z];
  // mozaik çizgileri
  ctx.strokeStyle = 'rgba(40,20,12,.25)'; ctx.lineWidth = 2;
  for (let X = -6000; X <= 6000; X += 420) { const a = P(X, 1), b = P(X, 40); ctx.beginPath(); ctx.moveTo(...a); ctx.lineTo(...b); ctx.stroke(); }
  // masalar: sıra sıra, uzaktan yakına; uzaktakiler sise (karanlığa) karışır: dizinin sonu görünmez
  const items = [];
  for (let zi = 0; zi < 26; zi++) for (let xi = -2; xi <= 5; xi++) {
    const Z = 1.45 + zi * .62, X = 280 + xi * 520 + (zi % 2) * 260;
    items.push({ X, Z });
  }
  items.sort((a, b) => b.Z - a.Z);
  for (const it of items) {
    const [x, y] = P(it.X, it.Z), k = 1 / it.Z;
    if (x < -200 || x > 2100 || y > 1200) continue;
    if (x > 1440 - 140 * k && y > 760) continue; // rozet bölgesi boş kalsın
    const fog = clamp((it.Z - 1.4) / 14);
    tableAt(ctx, x, y - 100 * k, k, mixCol('#6E5A48', '#3A1A12', fog), mixCol('#C9BCA0', '#4A221A', Math.min(1, fog * 1.15)), mixCol('#4A3A2E', '#2E120C', fog));
  }
  // öndeki masa: kehribar limon ağacı (tek renkli nesne), üstünde mumlu tablet; Seneca solda oturur, sağa (masaya) dönük... profil
  const fx = 1040, fy = 800, k = 1.35;
  tableAt(ctx, fx, fy, k, FR.amber, '#D8CCB0', FR.amberD);
  ctx.fillStyle = 'rgba(255,214,150,.25)'; ctx.beginPath(); ctx.ellipse(fx - 30, fy - 8, 110, 30, 0, 0, TAU); ctx.fill();
  // tablet (açık diptik, masada yatar)
  ctx.save(); ctx.translate(fx - 10, fy - 6); ctx.transform(1, 0, -.3, .42, 0, 0);
  for (const x0 of [-150, 4]) { ctx.fillStyle = '#9C7A52'; ctx.fillRect(x0, -60, 146, 120); ctx.fillStyle = '#2F2620'; ctx.fillRect(x0 + 10, -50, 126, 100); }
  ctx.strokeStyle = '#BFA06C'; ctx.lineWidth = 3; for (let i = 0; i < 4; i++) { ctx.beginPath(); ctx.moveTo(20, -36 + i * 22); ctx.lineTo(20 + 90 - (i === 3 ? 50 : 0), -36 + i * 22); ctx.stroke(); }
  ctx.restore();
  // Seneca: taburede, sola bakar (masaya), yazar
  const sS = 8.2, X = 1310, FL = 1180;
  const fS = { x: X, y: FL - 196 - 22, s: sS, dir: -1, sty: STY_FR, lk: LK_SEN, seed: 7, still: true, extra: drape(LK_SEN.himCol),
    p: { torso: .3, neck: .25, head: .3, handN: 'fist', handF: 'flat', ankN: 0, ankF: 0, mouthFlat: true },
    ik: { fN: [X - 190, FL + 60, 0], fF: [X - 160, FL + 60, 0], hN: [fx + 30, fy - 30], hF: [fx + 120, fy - 8] } };
  figure(ctx, fS);
  // kalem
  ctx.strokeStyle = '#2A2420'; ctx.lineWidth = 5; ctx.lineCap = 'round'; ctx.beginPath(); ctx.moveTo(fx + 26, fy - 56); ctx.lineTo(fx - 2, fy - 12); ctx.stroke();
  post(ctx, 0, {});
  if (yazili) kapakYazi(ctx, 'YOKSULLUĞU', 'ÖĞÜTLEDİ', FR.amberL, 1);
}
function renderKapak(ctx, v) {
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, CW, CH);
  const [k, m] = v.split(':');
  if (k === 'B') kapakB(ctx, m !== 'yazisiz'); else kapakA(ctx, m !== 'yazisiz');
}
