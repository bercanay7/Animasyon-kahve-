// Kapak taslakları (1920×1080'de çizilir, 1280×720'ye küçültülür). Kapak sistemi: yazı sol üstte Bebas fildişi, figür sağda,
// tek vurgu kelimesi görüntüdeki tek renkli nesnenin renginde. Süre rozeti bölgesi (1920 ölçeğinde x 1440–1874, y 829–1034) düz ve boş.
// ?kapak=A:yazili | A:yazisiz | B:yazili | B:yazisiz
'use strict';
const KAPAK = { fs: 300, x: 78, y1: 318, y2: 612 };
function kapakYazi(ctx, l1, l2, acc, accWord) {
  ctx.save(); baseView(ctx);
  ctx.font = `400 ${KAPAK.fs}px "Bebas Neue"`; ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic';
  ctx.shadowColor = 'rgba(20,8,4,.7)'; ctx.shadowBlur = 28; ctx.shadowOffsetY = 4;
  // tek vurgu kelimesi: satırdaki kelimeler ayrı ayrı yazılır, yalnız accWord vurgu renginde
  const line = (s, y) => { let x = KAPAK.x; const sp = ctx.measureText(' ').width; for (const w of s.split(' ')) { ctx.fillStyle = w === accWord ? acc : '#F3EAD7'; ctx.fillText(w, x, y); x += ctx.measureText(w).width + sp; } };
  line(l1, KAPAK.y1); line(l2, KAPAK.y2);
  window.KAPAK_OLCU = { w1: ctx.measureText(l1).width, w2: ctx.measureText(l2).width, cap: ctx.measureText('K').actualBoundingBoxAscent };
  ctx.restore();
}

// ---- A: "KENDİNE / YAZDI" · siluet içinde sahne: sağda Marcus'un ¾ koyu baş silueti (kıvırcık saç, dolgun sakal);
// başın içinde açık tonlu çadır, deftere eğilmiş küçük figür ve kandil (vurgu: kandil ışığı). Işık başın içinde, kenarında değil (hale yok).
// ¾ baş: yüz sola (yazıya) döner; burun yanak çizgisinden az taşar; göz, ağız yok (siluet: bembeyaz göz yok)
const HEAD_A = [
  [1236, 214], [1196, 290], [1176, 352], [1170, 392], [1150, 430], [1128, 470], [1134, 488], [1156, 500],   // alın, kaş, burun ucu
  [1146, 530], [1136, 580], [1142, 650], [1164, 718], [1204, 778], [1262, 812], [1318, 820],                // bıyık, sakal önü, sakal ucu
  [1352, 806], [1380, 830], [1372, 900], [1290, 960], [1200, 1010], [1160, 1100],                           // boyun önü, yakın omuz (aşağı, kadraj dışı)
  [1980, 1100], [1980, 860], [1840, 800], [1720, 760], [1660, 700],                                          // uzak omuz (düz koyu kütle; rozet bölgesinde ayrıntı yok)
  [1640, 610], [1662, 520], [1672, 420], [1650, 310], [1598, 210], [1520, 140], [1420, 108], [1320, 132]      // ense, kafatası
];
// saç ve sakal bukleleri: konturun dışına taşan küçük yuvarlak tümsekler (kıvırcık okunsun; büyük tek yuvarlak baş değil)
function curlEdge(ctx, pts, i0, i1, r, seed) {
  const R = rng(seed);
  for (let i = i0; i < i1; i++) { const a = pts[i], b = pts[i + 1], L = Math.hypot(b[0] - a[0], b[1] - a[1]), n = Math.max(1, Math.round(L / (r * 1.3)));
    for (let k = 0; k < n; k++) { const u = (k + .5) / n, x = lerp(a[0], b[0], u), y = lerp(a[1], b[1], u); ctx.beginPath(); ctx.arc(x, y, r * (.8 + R() * .4), 0, TAU); ctx.fill(); } }
}
function kapakA(ctx, yazili) {
  baseView(ctx);
  // duvar: Pompei kırmızısı pano, kısık krem çerçeve, alt bant siyah (rozet bölgesi düz)
  const DADO = 812;
  brushRect(ctx, -20, -20, 1960, DADO + 20, '#A63A2B', 901, { dens: .7 });
  frameLines(ctx, 30, 40, 1860, DADO - 40, 0, '#B98466', 3, 903);
  frameLines(ctx, 30, 40, 1860, DADO - 40, 12, FR.redD, 2, 905);
  brushRect(ctx, -20, DADO, 1960, 300, FR.black, 907, { dens: .5 });
  brushLine(ctx, [-20, DADO + 7], [1940, DADO + 7], '#8E6A3A', 4, 908);
  // baş silueti
  ctx.save();
  ctx.fillStyle = STY_FR.fill; ctx.beginPath(); spline(ctx, HEAD_A, true, .6); ctx.fill();
  curlEdge(ctx, HEAD_A, 0, 1, 20, 3); curlEdge(ctx, HEAD_A, 27, HEAD_A.length - 1, 22, 4); curlEdge(ctx, [HEAD_A[HEAD_A.length - 1], HEAD_A[0]], 0, 1, 22, 5);
  curlEdge(ctx, HEAD_A, 9, 14, 17, 6);
  // pencere: başın içinde (kafatası ve yüz), konturdan içeride; altında sakal ve boyun koyu kalır
  const WIN = [[1250, 250], [1214, 330], [1206, 420], [1222, 520], [1270, 600], [1360, 640], [1470, 640], [1570, 590], [1616, 500], [1618, 390], [1580, 270], [1500, 196], [1400, 170], [1310, 196]];
  ctx.beginPath(); spline(ctx, WIN, true, .8); ctx.clip();
  // içerideki sahne (açık): çadır bezi, dam dikişleri, masa, deftere eğilmiş küçük Marcus, kandil (pencerenin ortasında)
  ctx.save(); ctx.translate(1415, 440); ctx.scale(.42, .42); ctx.translate(-1170, -620);
  tentInterior(ctx, 0, { FL: C_FL, eave: 360, mat: [520, 1300] });
  ctx.fillStyle = 'rgba(70,40,20,.30)'; ctx.fillRect(-2000, -2000, 6000, 6000); // içerisi kandilden sönük: en parlak nokta kandil
  ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 1210, 600, 700, 'rgba(255,214,150,.6)'); ctx.restore();
  window.FIG_T = 0;
  marcusDesk(ctx, 0, { write: 1, lines: .8 });
  oilLamp(ctx, 1150, C_FL - 266, 1.25, 0, { br: 1, R: 300 });
  ctx.restore();
  ctx.restore();
  // pencerenin kenarı: koyu siluetle yumuşak birleşim (ışık kenara taşmasın)
  ctx.save(); ctx.strokeStyle = 'rgba(43,30,24,.55)'; ctx.lineWidth = 14; ctx.beginPath(); spline(ctx, [[1250, 250], [1214, 330], [1206, 420], [1222, 520], [1270, 600], [1360, 640], [1470, 640], [1570, 590], [1616, 500], [1618, 390], [1580, 270], [1500, 196], [1400, 170], [1310, 196]], true, .8); ctx.stroke(); ctx.restore();
  post(ctx, 0, {});
  if (yazili) kapakYazi(ctx, 'KENDİNE', 'YAZDI', LAMP.acc, 'KENDİNE');
}

// ---- B: "ADLARINI BİLMEK / İSTEMEDİ" · kanıt nesnesi: mangal + mühürlü tomar demeti, tek renk alev (vurgu İSTEMEDİ, alevin turuncusu) ----
function kapakB(ctx, yazili) {
  baseView(ctx);
  const DADO = 812;
  brushRect(ctx, -20, -20, 1960, DADO + 20, '#8E3226', 911, { dens: .7 });
  frameLines(ctx, 30, 40, 1860, DADO - 40, 0, '#A9745A', 3, 913);
  frameLines(ctx, 30, 40, 1860, DADO - 40, 12, '#6E2219', 2, 915);
  brushRect(ctx, -20, DADO, 1960, 300, FR.black, 917, { dens: .5 });
  brushLine(ctx, [-20, DADO + 7], [1940, DADO + 7], '#8E6A3A', 4, 918);
  // ateşin duvara düşen sıcak ışığı (yumuşak; disk yok)
  ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 1180, 560, 700, 'rgba(255,170,90,.7)'); ctx.restore();
  const t = 1.3, bx = 1170, by = 690, k = .78;
  brazier(ctx, bx, by, k, t, { heat: .9 });
  sealedBundle(ctx, bx + 8, by - 40, .74, { char: .45 });
  flame(ctx, bx - 100, by - 34, 330, t, 1, 3);
  flame(ctx, bx - 40, by - 44, 210, t + .7, .7, 7);
  smoke(ctx, bx - 120, by - 330, t, .35, 2);
  post(ctx, 0, {});
  if (yazili) kapakYazi(ctx, 'ADLARINI BİLMEK', 'İSTEMEDİ', FIRE.acc, 'İSTEMEDİ');
}
function renderKapak(ctx, v) {
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, CW, CH);
  const [k, m] = v.split(':');
  if (k === 'B') kapakB(ctx, m !== 'yazisiz'); else kapakA(ctx, m !== 'yazisiz');
}
