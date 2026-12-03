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
// tur 3: Roma büstü profili: düz burun (alından uca tek çizgi), dudak çıkıntısı YOK (bıyıktan sakala düz iner), sakalın kenarı belirgin
const HEAD_A = [
  [1240, 210], [1206, 280], [1190, 350], [1186, 384], [1162, 430], [1138, 474], [1146, 490], [1166, 498],   // alın, kaş, düz burun, burun altı
  [1164, 524], [1158, 570], [1154, 640], [1168, 714], [1206, 776], [1262, 810], [1318, 818],                // bıyıktan sakala düz; sakal önü, sakal ucu
  [1352, 806], [1380, 830], [1372, 900], [1290, 960], [1200, 1010], [1160, 1100],                           // boyun önü, yakın omuz
  [1980, 1100], [1980, 860], [1840, 800], [1720, 760], [1660, 700],                                          // uzak omuz (düz kütle; rozet bölgesinde ayrıntı yok)
  [1640, 610], [1662, 520], [1672, 420], [1650, 310], [1598, 210], [1520, 140], [1420, 108], [1320, 132]      // ense, kafatası
];
// saç ve sakal bukleleri: konturun dışına taşan küçük yuvarlak tümsekler (kıvırcık okunsun; büyük tek yuvarlak baş değil)
function curlEdge(ctx, pts, i0, i1, r, seed) {
  const R = rng(seed);
  for (let i = i0; i < i1; i++) { const a = pts[i], b = pts[i + 1], L = Math.hypot(b[0] - a[0], b[1] - a[1]), n = Math.max(1, Math.round(L / (r * 1.3)));
    for (let k = 0; k < n; k++) { const u = (k + .5) / n, x = lerp(a[0], b[0], u), y = lerp(a[1], b[1], u); ctx.beginPath(); ctx.arc(x, y, r * (.8 + R() * .4), 0, TAU); ctx.fill(); } }
}
// tur 2: ¾'e yakın baş (A2): burun konturdan taşmaz; sol konturda uzak kaş çıkıntısı, göz çukuru ve elmacık; sağda kulak. Göz, ağız yok.
const HEAD_A2 = [
  [1250, 200], [1214, 280], [1200, 350], [1212, 378], [1196, 404], [1204, 440], [1190, 482], [1196, 522], [1178, 562],   // alın, uzak kaş, göz çukuru, elmacık
  [1168, 640], [1188, 720], [1236, 790], [1310, 832], [1370, 840],                                                     // sakal (önde, dolgun)
  [1350, 900], [1250, 950], [1150, 1010], [1110, 1100], [1980, 1100], [1980, 860], [1820, 792], [1660, 744],            // boyun, omuzlar (düz koyu kütle)
  [1606, 650], [1640, 590], [1680, 540], [1682, 478], [1652, 446],                                                     // ense, kulak
  [1664, 360], [1640, 262], [1580, 182], [1480, 130], [1370, 128], [1290, 160]                                         // kafatası
];
const WIN_A = [[1250, 250], [1214, 330], [1206, 420], [1222, 520], [1270, 600], [1360, 640], [1470, 640], [1570, 590], [1616, 500], [1618, 390], [1580, 270], [1500, 196], [1400, 170], [1310, 196]];
const WIN_A2 = [[1262, 246], [1236, 330], [1236, 430], [1258, 520], [1306, 592], [1394, 626], [1500, 606], [1576, 548], [1606, 456], [1598, 346], [1550, 246], [1462, 192], [1362, 190]];
const HEAD_COL = '#4A2C20', HEAD_LN = '#B8833F';
// büst iç çizgileri (okra kazıma): sakalın kenarı (yanaktan çeneye), sakalda kısa kıvrımlar, saç diplerinde kısa bukle virgülleri, boyun çizgisi
function headLines(ctx, v2) {
  ctx.save(); ctx.strokeStyle = HEAD_LN; ctx.lineCap = 'round'; ctx.lineWidth = 4.5;
  // sakalın ön kenarı: bıyıktan yanağa doğru kısa çizgi (yüzü saran kayış/maske değil)
  const x0 = v2 ? 1196 : 1166;
  ctx.beginPath(); ctx.moveTo(x0, 522); ctx.quadraticCurveTo(x0 + 26, 560, x0 + 70, 590); ctx.stroke();
  // sakal bukleleri: sakal alanının tamamına dağınık kısa kıvrımlar
  ctx.lineWidth = 3.5; const R = rng(7);
  for (let i = 0; i < 40; i++) { const x = lerp(x0 + 10, 1470, R()), y = lerp(620, 800, R());
    const inBeard = y > 640 + Math.max(0, x - 1260) * .0 && y < 800 - Math.max(0, x - 1330) * .9 && (x > x0 + 6 + Math.max(0, 700 - y) * .3) && !(y < 660 && x > 1260 && x < 1560);
    if (!inBeard) continue; ctx.beginPath(); ctx.moveTo(x, y); ctx.quadraticCurveTo(x + 9, y + 10, x + 1, y + 20); ctx.stroke(); }
  // saç: kısa bukle virgülleri, iki düzensiz sıra (tek dizi taç gibi okunuyordu)
  for (let i = 0; i < 30; i++) { const a = lerp(-2.7, -.15, R()), rr = lerp(.92, 1.05, R()), x = 1415 + Math.cos(a) * 236 * rr, y = 410 + Math.sin(a) * 268 * rr;
    const b = R() * 6; ctx.beginPath(); ctx.moveTo(x - 6, y + 2); ctx.quadraticCurveTo(x + Math.cos(b) * 3, y - 9, x + 7, y - 1 + Math.sin(b) * 3); ctx.stroke(); }
  ctx.restore();
}
function kapakA(ctx, yazili, v2) {
  baseView(ctx);
  // duvar: Pompei kırmızısı pano, kısık krem çerçeve, alt bant siyah (rozet bölgesi düz)
  const DADO = 812;
  brushRect(ctx, -20, -20, 1960, DADO + 20, '#A63A2B', 901, { dens: .7 });
  frameLines(ctx, 30, 40, 1860, DADO - 40, 0, '#B98466', 3, 903);
  frameLines(ctx, 30, 40, 1860, DADO - 40, 12, FR.redD, 2, 905);
  brushRect(ctx, -20, DADO, 1960, 300, FR.black, 907, { dens: .5 });
  brushLine(ctx, [-20, DADO + 7], [1940, DADO + 7], '#8E6A3A', 4, 908);
  const HP = v2 ? HEAD_A2 : HEAD_A, WIN = v2 ? WIN_A2 : WIN_A, n = HP.length;
  ctx.save();
  // tur 3: siluet pişmiş toprak koyu kahvesi (siyah değil), iç çizgiler okra; saç kısa bukle kütlesi (küçük, sık tümsek), top/topuz değil
  ctx.fillStyle = HEAD_COL; ctx.beginPath(); spline(ctx, HP, true, .6); ctx.fill();
  if (v2) { curlEdge(ctx, HP, 0, 1, 12, 3); curlEdge(ctx, HP, 26, n - 1, 13, 4); curlEdge(ctx, [HP[n - 1], HP[0]], 0, 1, 13, 5); curlEdge(ctx, HP, 8, 13, 11, 6); }
  else { curlEdge(ctx, HP, 0, 1, 12, 3); curlEdge(ctx, HP, 27, n - 1, 13, 4); curlEdge(ctx, [HP[n - 1], HP[0]], 0, 1, 13, 5); curlEdge(ctx, HP, 9, 14, 11, 6); }
  headLines(ctx, v2);
  // pencere: başın içinde; kenarı çizgi değil, koyu siluete yumuşak geçiş (tur 2: açık halka kenarı söndü)
  ctx.beginPath(); spline(ctx, WIN, true, .8); ctx.clip();
  ctx.save(); ctx.translate(1415, 440); ctx.scale(.42, .42); ctx.translate(-1100, -620);
  tentInterior(ctx, 0, { FL: C_FL, eave: 360, mat: [520, 1300] });
  ctx.fillStyle = 'rgba(70,40,20,.30)'; ctx.fillRect(-2000, -2000, 6000, 6000); // içerisi kandilden sönük: en parlak nokta kandil
  ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 1210, 600, 700, 'rgba(255,214,150,.6)'); ctx.restore();
  window.FIG_T = 0;
  marcusDesk(ctx, 0, { write: 1, lines: .8 });
  oilLamp(ctx, 1150, C_FL - 266, 1.25, 0, { br: 1, R: 300 });
  ctx.restore();
  ctx.filter = `blur(${22 * RS}px)`; ctx.strokeStyle = HEAD_COL; ctx.lineWidth = 56; ctx.beginPath(); spline(ctx, WIN, true, .8); ctx.stroke(); ctx.filter = 'none';
  ctx.restore();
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
  ctx.save(); ctx.globalCompositeOperation = 'soft-light'; glow(ctx, 1200, 500, 760, 'rgba(255,170,90,.7)'); ctx.restore();
  const t = 1.3, bx = 1200, by = 660, k = .92; // tur 2: mangal %18 büyük ve 30 px yukarıda (alev yazıya değmesin); rozet bölgesine girmez
  brazier(ctx, bx, by, k, t, { heat: .9 });
  sealedBundle(ctx, bx + 9, by - 47, .87, { char: .45 });
  flame(ctx, bx - 118, by - 40, 268, t, 1, 3);
  flame(ctx, bx - 47, by - 52, 190, t + .7, .7, 7);
  // tur 2: duman kaldırıldı (yazının içine yükseliyordu)
  post(ctx, 0, {});
  if (yazili) kapakYazi(ctx, 'ADLARINI BİLMEK', 'İSTEMEDİ', FIRE.acc, 'İSTEMEDİ');
}
function renderKapak(ctx, v) {
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, CW, CH);
  const [k, m] = v.split(':');
  if (k === 'B') kapakB(ctx, m !== 'yazisiz'); else kapakA(ctx, m !== 'yazisiz', k === 'A2');
}
