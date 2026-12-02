// Kapak taslakları, tur 2 (merkez onayı). 1920×1080'de çizilir, 1280×720'ye küçültülür. Kapak sistemi: yazı sol üstte Bebas fildişi, figür sağda,
// tek vurgu kelimesi görüntüdeki tek renkli nesnenin renginde. Süre rozeti bölgesi (x 1440–1875, y 830–1035) boş ve düz.
// A "ACIYA / GÜLÜMSEDİ" (A, B'yi etkiliyor): kölenin baş + omuz yakın planı, sakin kapalı ağızlı gülümseme (168 px'te okunacak kalınlıkta);
//   alt kenarda efendinin iki eli kölenin incik kemiğini kavrar, bileğinde altın halka (tek renkli nesne). Zemin açık terrakotta; yazının arkası koyu toprak.
// B "BELKİ HİÇ / OLMADI" (ostrakon): bacak sahnesinin önünde, üstüne ΥΠΟ ΡΕΥΜΑΤΟΣ kazınmış siyah sırlı pişmiş toprak kırığı; vurgu HİÇ = kazımanın kil rengi.
'use strict';
const KAPAK = { fs: 300, x: 78 };
function kapakText(ctx, lines) {
  ctx.save(); baseView(ctx);
  ctx.font = `400 ${KAPAK.fs}px "Bebas Neue"`; ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic';
  ctx.shadowColor = 'rgba(40,18,8,.55)'; ctx.shadowBlur = 22;
  for (const [words, y] of lines) { let x = KAPAK.x; for (const [w, c] of words) { ctx.fillStyle = c; ctx.fillText(w, x, y); x += ctx.measureText(w + ' ').width; } }
  ctx.restore();
}
// kapak zemini: sağda açık terrakotta (figürün arkası), solda yazının arkasında koyu toprak (fildişi yazı okunsun). Başın arkasında ışık lekesi yok.
function kapakGround(ctx) {
  const g = ctx.createLinearGradient(0, 0, W, 0);
  g.addColorStop(0, '#5E2E1B'); g.addColorStop(.42, '#7E4428'); g.addColorStop(.62, '#B07A52'); g.addColorStop(1, '#C08A60');
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
}
// rozet köşesi: zemin rengiyle düz (figürün omzu oraya taşarsa zemine erir)
function rozetFlat(ctx, col = '192,138,96') {
  const g = ctx.createRadialGradient(1660, 1060, 140, 1660, 1060, 520); g.addColorStop(0, `rgba(${col},1)`); g.addColorStop(.6, `rgba(${col},.95)`); g.addColorStop(1, `rgba(${col},0)`);
  ctx.fillStyle = g; ctx.fillRect(1000, 520, 920, 560);
}
// alt kenar: kölenin inciği (yatay, kadrajın altına taşar) ve onu kavrayan iki el; kollar sol alt köşeden, efendi kadraj dışında
function kapakLeg(ctx) { // kölenin bacağı: ayak (solda, aşağı bakar) — incik — diz — uyluk gövdeye çıkar; sopa/değnek okunmasın diye ayak ve diz çizilir
  // bacak kadrajın altından girer (diz kadraj dışında, sağ altta), incik sola yükselir; köle oturuyor, bacağı efendinin elinde
  const ank = [400, 880], kn = [1250, 1160];
  const pts = smoothLimbPts([ank, lerp2(ank, kn, .3), lerp2(ank, kn, .7), kn], [[34, 36], [44, 48], [52, 54], [60, 60]]);
  ctx.save(); ctx.beginPath(); spline(ctx, pts, true, .75); ctx.fillStyle = SK.clayD; ctx.fill(); ctx.lineWidth = 4; ctx.strokeStyle = SK.ink; ctx.stroke(); // bacak yüzden koyu: tek odak yüz
  // ayak: bilekten aşağı-sola
  ctx.translate(ank[0] - 4, ank[1] + 4); ctx.rotate(-.93); ctx.scale(-26, 26);
  ctx.beginPath(); spline(ctx, FOOT); ctx.fill(); ctx.lineWidth = 4 / 26; ctx.stroke();
  ctx.beginPath(); ctx.moveTo(9.0, 3.0); ctx.lineTo(9.4, 2.1); ctx.moveTo(7.7, 3.0); ctx.lineTo(8.1, 2.2); ctx.lineWidth = 2.4 / 26; ctx.stroke();
  ctx.restore();
  // diz kapağı kazıması (tek kavis), kırık/yara yok
  ctx.strokeStyle = SK.ink; ctx.lineWidth = 2.4; ctx.beginPath(); ctx.moveTo(ank[0] + 160, ank[1] + 8); ctx.quadraticCurveTo(lerp(ank[0], kn[0], .5), lerp(ank[1], kn[1], .5) - 30, kn[0] - 160, kn[1] - 40); ctx.stroke(); // incik kemiği hattı
}
function kapakHands(ctx) { // efendinin iki eli bileği ve inciği kavrar; kollar soldan (efendi kadrajın solunda, gölgede), koyu tonda
  const tE = 'rgba(70,34,20,.5)';
  grabArm(ctx, [420, 1460], [880, 1010], 26, { wr: -.35, bend: 1, hs: .72, tint: tE });
  const a = grabArm(ctx, [80, 1420], [600, 940], 26, { wr: -.45, bend: 1, hs: .72, tint: tE });
  bracelet(ctx, a.el, a.wr, 26);
}
function kapakA(ctx) {
  baseView(ctx); kapakGround(ctx);
  // köle: baş + omuz yakın plan, sola (yazıya) bakar; yüz tek odak (ışık yüzün önünde, başın arkasında değil)
  const s = 30, P = kPose(0, true);
  const f = { x: 1560, y: 1550, s, dir: -1, sty: STY_EPK, lk: { ...LK_KOLE, jaw: false }, seed: 7, idle: 0, still: true, noFarArm: true, faceW: 2.6,
    p: { torso: .06, neck: .04, head: -.02, hipN: 1.5, knN: 1.5, hipF: 1.5, knF: 1.5, handN: 'flat', smile: .55, blink: 0, brow: -.05 },
    ik: { hN: [1520, 1570] } };
  const { J, M } = joints(ctx, f), hp = headPt(ctx, J, M, [4, -5]);
  shadedFigure(ctx, f, { tint: 'rgba(60,30,18,.22)', light: { x: hp[0] - 60, y: hp[1] + 20, r: 300, c: 'rgba(255,222,176,A)', a: .9 } });
  kapakLeg(ctx);
  rozetFlat(ctx);
  kapakHands(ctx);
  window.KAPAK_YUZ = hp;
}
// ostrakon: siyah sırlı yüz, kırık kenarında kil kesit, harfler kazınmış (kilin rengi). Biçim: asimetrik, kenarları düz kırık; yuvarlak tepe (mezar taşı) ve simetrik oval (kalkan) yok.
const OSTR = { col: '#E39A5C' };
function ostrakon(ctx, cx, cy, ang) {
  // düzensiz, dişli kırık kenar (tabela/plaka okunmasın); üst kenarda vazonun kendi süsünden kalan meander parçası (vazo kırığı olduğu okunsun)
  const P = [[-430, -50], [-350, -150], [-250, -138], [-150, -196], [-20, -170], [120, -205], [250, -168], [330, -190], [420, -96], [380, -10], [440, 70], [300, 150], [170, 128], [40, 176], [-110, 150], [-250, 168], [-330, 100], [-400, 72]];
  ctx.save(); ctx.translate(cx, cy); ctx.rotate(ang);
  ctx.save(); ctx.translate(14, 18); ctx.beginPath(); poly(ctx, P); ctx.fillStyle = 'rgba(40,18,8,.45)'; ctx.fill(); ctx.restore(); // yere düşen gölge
  ctx.beginPath(); poly(ctx, P.map(([x, y]) => [x, y + 16])); ctx.fillStyle = SK.clayD; ctx.fill(); // kırık kesit (kalınlık)
  ctx.beginPath(); poly(ctx, P); ctx.fillStyle = SK.clay; ctx.fill(); // kesit kenarı
  ctx.beginPath(); poly(ctx, P.map(([x, y]) => [x * .965, y * .93 - 4])); ctx.fillStyle = '#1E1410'; ctx.fill(); // siyah sır yüz
  // sırda hafif yanal parlama (düz, halka değil)
  const g = ctx.createLinearGradient(-400, -170, 300, 170); g.addColorStop(0, 'rgba(255,230,200,.10)'); g.addColorStop(.5, 'rgba(255,230,200,0)'); ctx.fillStyle = g; ctx.fill();
  ctx.lineWidth = 3; ctx.strokeStyle = SK.ink; ctx.beginPath(); poly(ctx, P); ctx.stroke();
  ctx.save(); ctx.beginPath(); poly(ctx, P.map(([x, y]) => [x * .965, y * .93 - 4])); ctx.clip(); meander(ctx, -440, 460, -182, 30, 'rgba(201,112,63,.75)'); ctx.restore();
  // Suda: ὑπὸ ῥεύματος ('akıntı / romatizma yüzünden'): büyük harf, sırrın içine kazınmış (kil görünür)
  dipinto(ctx, 'ΥΠΟ', -290, -112, 86, { col: OSTR.col, align: 'left', p: 1, w: .085, ls: .3, seed: 3 });
  dipinto(ctx, 'ΡΕΥΜΑΤΟΣ', -340, 8, 86, { col: OSTR.col, align: 'left', p: 1, w: .085, ls: .25, seed: 4 });
  ctx.restore();
}
function kapakB(ctx) {
  // arkada bacak sahnesi (D'nin ilk çekimi), bastırılmış; önde ostrakon
  baseView(ctx); camAt(ctx, 960, 560, 1.0);
  epkGlaze(ctx, { x: 1300, y: 420, r: 1300 }); wallBand(ctx, 150); epkFloor(ctx, KD.fl);
  kDraw(ctx, 0, kPose(0, true), { still: true });
  baseView(ctx);
  const g = ctx.createLinearGradient(0, 0, W, 0); g.addColorStop(0, 'rgba(70,34,20,.92)'); g.addColorStop(.45, 'rgba(90,46,28,.7)'); g.addColorStop(1, 'rgba(110,62,40,.45)');
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  ostrakon(ctx, 1320, 610, -.12);
  rozetFlat(ctx, '120,70,46');
}
function renderKapak(ctx, v) {
  const [which, mode] = (v || 'A:yazili').split(':');
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, CW, CH);
  if (which === 'A') kapakA(ctx); else kapakB(ctx);
  post(ctx, 0, { kapak: true });
  if (mode === 'yazisiz') return;
  if (which === 'A') kapakText(ctx, [[[['ACIYA', SK.ivory]], 318], [[['GÜLÜMSEDİ', SK.gold]], 612]]);
  else kapakText(ctx, [[[['BELKİ', SK.ivory], ['HİÇ', OSTR.col]], 318], [[['OLMADI', SK.ivory]], 612]]);
}
