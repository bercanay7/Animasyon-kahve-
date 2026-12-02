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
  const sG = 8.0, gx = 1665;
  const fG = { x: gx, y: DADO - 48 * sG + 6, s: sG, dir: -1, lk: { ...LK_NER_A },
    p: { torso: -.07, neck: -.08, head: -.2, shN: .04, elN: .12, shF: .05, elF: .14, // tur 3: kollar yanlarda (selam okunmasın)
      handN: 'flat', handF: 'flat', ankN: 0, ankF: 0 },
    ik: { fN: [gx - 14, DADO + 3, 0], fF: [gx + 14, DADO + 3, 0] } }; // ayaklar dado çizgisinde (rozet bölgesi y ≥ 829 dışında)
  castShadow(ctx, fG, { a: .62, col: '#2E0A06', blur: 1.5 });
  { const { J, M } = joints(ctx, fG); laurel(ctx, J, M, 1, { p: 1, k: 1.8 }); }
  // tur 2: figürler %20 büyük ve bir grup: Seneca oturur (sandalye kadraj altında), öne eğik, çocuğa bakar; çocuk dizinin yanında ayakta.
  // Dirsek bükük, el çocuğun omzunun üstünde (doğal yükseklik; kutsama gibi yukarıda değil)
  const sS = 10.3, xs = 1325, PY = 1010;
  const fB = { x: 1090, y: 985, s: 7.6, dir: -1, sty: STY_FR, lk: LK_NER_C, seed: 41, still: true,
    p: { torso: -.02, neck: .0, head: -.04, shN: .1, elN: .3, shF: .05, elF: .25, handN: 'flat', handF: 'flat', hipN: 0, knN: 0, hipF: .05, knF: 0, mouthFlat: true } };
  const fS = { x: xs, y: PY, s: sS, dir: -1, sty: STY_FR, lk: LK_SEN, seed: 7, still: true, extra: drape(LK_SEN.himCol),
    p: { torso: .05, neck: .08, head: .2, handN: 'flat', handF: 'flat', shF: .05, elF: .4, hipN: 1.5, knN: 1.4, hipF: 1.45, knF: 1.35, mouthFlat: true }, ik: {} };
  const jb = joints(ctx, fB), shB = jointPt(ctx, jb.M, add(jb.J.shoulder, [-2.2, 3.4])); // omzun arka-üstü (boyun ve göğüs değil)
  fS.ik.hN = [shB[0] + 2, shB[1] + 2];
  { const { J, M } = joints(ctx, fS), th = jointPt(ctx, M, lerp2(J.hip, J.LF.knee, .6)); fS.ik.hF = [th[0] + 10, th[1] - 8]; }
  figure(ctx, fB); figure(ctx, fS);
  // rozet köşesi düz: siyah bant zaten düz; ek kararma yok
  post(ctx, 0, {});
  if (yazili) kapakYazi(ctx, 'ZORBAYI O', 'YETİŞTİRDİ', FR.gold, 1);
}

// ---- B: "YOKSULLUĞU / ÖĞÜTLEDİ": sonu görünmeyen aynı masalar dizisi (fildişi ayaklar); öndeki masada Seneca yazar (vurgu: kehribar masa) ----
// tur 2: lüks yuvarlak limon ağacı masa: kalın tabla (yan kalınlık + dalgalı damar; eş merkezli halka YOK: hedef okunmasın),
// üç kıvrık fildişi ayak (hayvan bacağı: diz dışa, bilek içe, pençe dışa)
function tableAt(ctx, x, y, k, top, leg, edge, grain = 'rgba(60,30,10,.35)') {
  const R = 150 * k, ry = 52 * k, th = 30 * k, L = 105 * k; // tur 3: geniş kalın tabla, kısa ayak (tabure okunmasın)
  const legAt = (lx, ly, sg, col) => { ctx.fillStyle = col; ctx.strokeStyle = 'rgba(40,24,14,.6)'; ctx.lineWidth = Math.max(1, 2 * k);
    ctx.beginPath(); ctx.moveTo(lx - 9 * k, ly); ctx.bezierCurveTo(lx + sg * 26 * k - 9 * k, ly + L * .3, lx + sg * 2 * k - 6 * k, ly + L * .7, lx + sg * 4 * k - 4 * k, ly + L * .88);
    ctx.quadraticCurveTo(lx + sg * 22 * k, ly + L * .9, lx + sg * 24 * k, ly + L); ctx.lineTo(lx - sg * 6 * k, ly + L);
    ctx.bezierCurveTo(lx + sg * 2 * k + 4 * k, ly + L * .75, lx + sg * 12 * k + 6 * k, ly + L * .35, lx + 9 * k, ly); ctx.closePath(); ctx.fill(); ctx.stroke(); };
  legAt(x, y + th + ry * .55, 0, mixCol(leg, '#000', .25));
  legAt(x - R * .62, y + th + ry * .3, -1, leg); legAt(x + R * .62, y + th + ry * .3, 1, leg);
  ctx.fillStyle = edge; ctx.beginPath(); ctx.ellipse(x, y + th, R, ry, 0, 0, PI); ctx.lineTo(x - R, y); ctx.ellipse(x, y, R, ry, 0, PI, 0, true); ctx.closePath(); ctx.fill();
  ctx.fillStyle = top; ctx.beginPath(); ctx.ellipse(x, y, R, ry, 0, 0, TAU); ctx.fill();
  ctx.save(); ctx.beginPath(); ctx.ellipse(x, y, R, ry, 0, 0, TAU); ctx.clip(); ctx.strokeStyle = grain; ctx.lineWidth = Math.max(1, 2.4 * k);
  for (let i = 0; i < 6; i++) { const yy = y - ry + (i + .5) * ry * 2 / 6; ctx.beginPath(); ctx.moveTo(x - R, yy); ctx.bezierCurveTo(x - R * .4, yy - 10 * k + i * 3 * k, x + R * .2, yy + 12 * k, x + R, yy - 6 * k); ctx.stroke(); }
  ctx.restore();
  ctx.strokeStyle = 'rgba(30,14,6,.5)'; ctx.lineWidth = Math.max(1, 2 * k); ctx.beginPath(); ctx.ellipse(x, y, R, ry, 0, 0, TAU); ctx.stroke();
}
function kapakB(ctx, yazili) {
  baseView(ctx);
  // salon: arkası (sol üst) karanlık kırmızı duvar ve derinlik; zemin açık mozaikten uzakta kararır
  const VX = 1150, VY = 170;
  const g = ctx.createLinearGradient(0, 0, 0, H); g.addColorStop(0, '#4A1C14'); g.addColorStop(.35, '#7A3526'); g.addColorStop(1, '#D29A7C'); // tur 3: zemin daha açık ve kırmızı
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  // zemin perspektifi: VX,VY kaçış noktası; derinlik z (1 yakın .. büyük uzak)
  const P = (X, Z) => [VX + (X) / Z, VY + 900 / Z];
  // mozaik çizgileri
  ctx.strokeStyle = 'rgba(40,20,12,.25)'; ctx.lineWidth = 2;
  for (let X = -6000; X <= 6000; X += 420) { const a = P(X, 1), b = P(X, 40); ctx.beginPath(); ctx.moveTo(...a); ctx.lineTo(...b); ctx.stroke(); }
  // masalar: sıra sıra, uzaktan yakına; uzaktakiler sise (karanlığa) karışır: dizinin sonu görünmez
  // tur 2: daha az ve daha büyük masa; yazı alanının arkasına masa konmaz (yazı temiz kalır)
  const items = [];
  for (let zi = 0; zi < 16; zi++) for (let xi = -1; xi <= 4; xi++) items.push({ X: 300 + xi * 760 + (zi % 2) * 380, Z: 1.7 + zi * .85 });
  items.sort((a, b) => b.Z - a.Z);
  for (const it of items) {
    const [x, y] = P(it.X, it.Z), k = 1.25 / it.Z, R = 130 * k;
    if (x < -200 || x > 2100 || y > 1200) continue;
    if (x - R < 1010 && y - 150 * k < 650) continue;   // yazı kutusu
    if (x + R > 1440 && y > 700) continue;            // rozet bölgesi boş kalsın
    if (Math.abs(x - 980) < 360 && y > 620) continue; // öndeki masa ve Seneca'nın yeri
    const fog = clamp((it.Z - 1.6) / 11);
    tableAt(ctx, x, y - 100 * k, k, mixCol('#7A6656', '#3A1A12', fog), mixCol('#CFC3A8', '#4A221A', Math.min(1, fog * 1.1)), mixCol('#4A3A2E', '#2E120C', fog), `rgba(50,30,20,${.3 * (1 - fog)})`);
  }
  // öndeki masa: kehribar limon ağacı (tek renkli nesne), üstünde mumlu tablet; Seneca solda oturur, sağa (masaya) dönük... profil
  const fx = 930, fy = 810, k = 1.35;
  tableAt(ctx, fx, fy, k / 1.1, FR.amber, '#DCD0B4', FR.amberD, 'rgba(110,50,10,.45)');
  ctx.fillStyle = 'rgba(255,214,150,.25)'; ctx.beginPath(); ctx.ellipse(fx - 30, fy - 8, 110, 30, 0, 0, TAU); ctx.fill();
  // tablet (açık diptik, masada yatar)
  ctx.save(); ctx.translate(fx - 10, fy - 6); ctx.transform(1, 0, -.3, .42, 0, 0);
  for (const x0 of [-150, 4]) { ctx.fillStyle = '#9C7A52'; ctx.fillRect(x0, -60, 146, 120); ctx.fillStyle = '#2F2620'; ctx.fillRect(x0 + 10, -50, 126, 100); }
  ctx.strokeStyle = '#BFA06C'; ctx.lineWidth = 3; for (let i = 0; i < 4; i++) { ctx.beginPath(); ctx.moveTo(20, -36 + i * 22); ctx.lineTo(20 + 90 - (i === 3 ? 50 : 0), -36 + i * 22); ctx.stroke(); }
  ctx.restore();
  // Seneca: taburede, sola bakar (masaya), yazar
  const sS = 8.2, X = 1195, FL = 1180;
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
