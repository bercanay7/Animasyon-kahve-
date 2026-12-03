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
  g.addColorStop(0, '#42200F'); g.addColorStop(.42, '#6E3A22'); g.addColorStop(.62, '#B8845A'); g.addColorStop(1, '#D29C70'); // son düzeltme: yazı tarafı koyu, figür tarafı açık (kontrast)
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
}
// rozet köşesi: zemin rengiyle düz (figürün omzu oraya taşarsa zemine erir)
function rozetFlat(ctx, col = '192,138,96') {
  const g = ctx.createRadialGradient(1660, 1060, 0, 1660, 1060, 560); g.addColorStop(0, `rgba(${col},1)`); g.addColorStop(.62, `rgba(${col},1)`); g.addColorStop(1, `rgba(${col},0)`);
  ctx.fillStyle = g; ctx.fillRect(1000, 520, 920, 560);
}
// alt kenar: kölenin inciği (yatay, kadrajın altına taşar) ve onu kavrayan iki el; kollar sol alt köşeden, efendi kadraj dışında
function kapakLeg(ctx) { // son düzeltme: ayak kadraj dışında. İncik alt sol köşede, iki ucu da kadraj dışında (kesik uzuv okunmasın): bilek sol kenarın, diz alt kenarın dışında
  const ank = [-120, 905], kn = [1080, 1200];
  const pts = smoothLimbPts([ank, lerp2(ank, kn, .35), lerp2(ank, kn, .7), kn], [[30, 32], [38, 50], [44, 64], [50, 56]]);
  ctx.save(); ctx.beginPath(); spline(ctx, pts, true, .75); ctx.fillStyle = SK.clayD; ctx.fill(); ctx.lineWidth = 7; ctx.strokeStyle = SK.ink; ctx.stroke(); ctx.restore();
  // kölenin khitonu dizin üstüne düşer: inciğin sağ ucu kumaşın altına girer (kesik uzuv / sopa okunmasın)
  ctx.save(); ctx.beginPath(); spline(ctx, [[700, 1120], [760, 1000], [830, 968], [930, 990], [1010, 1060], [1040, 1120]], true, .7);
  ctx.fillStyle = '#7A3A22'; ctx.fill(); ctx.lineWidth = 6; ctx.strokeStyle = SK.ink; ctx.stroke();
  ctx.lineWidth = 2.6; for (const [x0, x1] of [[790, 760], [860, 840], [930, 930]]) { ctx.beginPath(); ctx.moveTo(x0, 1000 + (x0 - 790) * .1); ctx.quadraticCurveTo(x0 + 10, 1060, x1, 1110); ctx.stroke(); }
  ctx.strokeStyle = SK.ink; ctx.lineWidth = 9; ctx.beginPath(); ctx.moveTo(712, 1095); ctx.quadraticCurveTo(745, 1010, 770, 995); ctx.stroke(); // etek kenarı (koyu sır bant)
  ctx.restore();
  ctx.strokeStyle = SK.ink; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(120, 905); ctx.quadraticCurveTo(450, 955, 800, 1060); ctx.stroke(); // incik kemiği hattı
}
function kapakHands(ctx) { // tek el inciği kavrayıp büker; kol alt kenardan (efendi kadraj dışında); bilekte altın halka (tek renkli nesne)
  const tE = 'rgba(70,34,20,.45)';
  const a = grabArm(ctx, [860, 1480], [470, 930], 26, { wr: -1.25, bend: -1, hs: .8, tint: tE, lw: 6 }); // el inciğin üstüne kapanır, parmaklar incik boyunca
  bracelet(ctx, a.el, a.wr, 26);
}
function kapakA(ctx) {
  baseView(ctx); kapakGround(ctx);
  // köle: baş + omuz yakın plan, sola (yazıya) bakar; yüz tek odak (ışık yüzün önünde, başın arkasında değil)
  const s = 30, P = kPose(0, true);
  const f = { x: 1560, y: 1550, s, dir: -1, sty: STY_EPK, lk: { ...LK_KOLE, jaw: false }, seed: 7, idle: 0, still: true, noFarArm: true, faceW: 2.6,
    p: { torso: .06, neck: .04, head: -.02, hipN: 1.5, knN: 1.5, hipF: 1.5, knF: 1.5, handN: 'flat', smile: .55, mouthW: 1.7, blink: 0, brow: -.05 },
    ik: { hN: [1520, 1570] } };
  const { J, M } = joints(ctx, f), hp = headPt(ctx, J, M, [4, -5]);
  shadedFigure(ctx, f, { tint: 'rgba(60,30,18,.22)', light: { x: hp[0] - 60, y: hp[1] + 20, r: 300, c: 'rgba(255,222,176,A)', a: .9 } });
  kapakLeg(ctx);
  rozetFlat(ctx, '210,156,112');
  kapakHands(ctx);
  window.KAPAK_YUZ = hp;
}
// ostrakon: siyah sırlı yüz, kırık kenarında kil kesit, harfler kazınmış (kilin rengi). Biçim: asimetrik, kenarları düz kırık; yuvarlak tepe (mezar taşı) ve simetrik oval (kalkan) yok.
const OSTR = { col: '#3A1A0C', face: '#E39C64' }; // tur 3: pişmiş toprak yüz, koyu kazıma harf (siyah levha okunmasın); HİÇ bu koyu renk
function ostrakon(ctx, cx, cy, ang) {
  // düzensiz, dişli kırık kenar (tabela/plaka okunmasın); üst kenarda vazonun kendi süsünden kalan meander parçası (vazo kırığı olduğu okunsun)
  const P = [[-430, -50], [-350, -150], [-250, -138], [-150, -196], [-20, -170], [120, -205], [250, -168], [330, -190], [420, -96], [380, -10], [440, 70], [300, 150], [170, 128], [40, 176], [-110, 150], [-250, 168], [-330, 100], [-400, 72]];
  ctx.save(); ctx.translate(cx, cy); ctx.rotate(ang);
  ctx.save(); ctx.translate(14, 18); ctx.beginPath(); poly(ctx, P); ctx.fillStyle = 'rgba(40,18,8,.45)'; ctx.fill(); ctx.restore(); // yere düşen gölge
  ctx.beginPath(); poly(ctx, P.map(([x, y]) => [x, y + 16])); ctx.fillStyle = SK.clayD; ctx.fill(); // kırık kesit (kalınlık)
  ctx.beginPath(); poly(ctx, P); ctx.fillStyle = SK.clayL; ctx.fill(); // kesit kenarı (açık)
  ctx.beginPath(); poly(ctx, P.map(([x, y]) => [x * .965, y * .93 - 4])); ctx.fillStyle = OSTR.face; ctx.fill(); // pişmiş toprak yüz (sırsız iç yüz)
  // sırda hafif yanal parlama (düz, halka değil)
  const g = ctx.createLinearGradient(-400, -170, 300, 170); g.addColorStop(0, 'rgba(255,230,200,.14)'); g.addColorStop(.5, 'rgba(255,230,200,0)'); ctx.fillStyle = g; ctx.fill();
  ctx.lineWidth = 6; ctx.strokeStyle = SK.ink; ctx.beginPath(); poly(ctx, P); ctx.stroke();
  ctx.save(); ctx.beginPath(); poly(ctx, P.map(([x, y]) => [x * .965, y * .93 - 4])); ctx.clip(); ctx.fillStyle = '#1E1410'; ctx.fillRect(-440, -215, 900, 60); meander(ctx, -440, 460, -182, 26, 'rgba(201,112,63,.85)'); ctx.restore(); // dış yüzden kalan siyah sırlı süs şeridi
  // Suda: ὑπὸ ῥεύματος ('akıntı / romatizma yüzünden'): büyük harf, sırrın içine kazınmış (kil görünür)
  dipinto(ctx, 'ΥΠΟ', -290, -112, 86, { col: OSTR.col, align: 'left', p: 1, w: .085, ls: .3, seed: 3 });
  dipinto(ctx, 'ΡΕΥΜΑΤΟΣ', -340, 8, 86, { col: OSTR.col, align: 'left', p: 1, w: .085, ls: .25, seed: 4 });
  ctx.restore();
}
function kapakB(ctx) {
  // arkada bacak sahnesi (D'nin ilk çekimi), sağa kaydırılmış (başı yazıdan ≥ 30 px uzak), hafif bastırılmış; önde ostrakon
  baseView(ctx); camAt(ctx, 700, 560, 1.0);
  epkGlaze(ctx, { x: 1300, y: 420, r: 1300 }); wallBand(ctx, 150); epkFloor(ctx, KD.fl);
  const R = kDraw(ctx, 0, kPose(0, true), { still: true });
  const T = ctx.getTransform(), toS = q => { const p = T.transformPoint(new DOMPoint(q[0], q[1])); return [p.x, p.y]; };
  const ank = toS(R.ank), kn = toS(R.knee);
  baseView(ctx);
  const g = ctx.createLinearGradient(0, 0, W, 0); g.addColorStop(0, 'rgba(158,98,64,.94)'); g.addColorStop(.44, 'rgba(158,98,64,.9)'); g.addColorStop(.52, 'rgba(120,70,44,.32)'); g.addColorStop(1, 'rgba(110,62,40,.36)');
  // yazının arkası orta terrakotta (fildişi BELKİ/OLMADI ve koyu HİÇ ikisi de okunur); sahne net, yalnız tonu kısık: tek odak ostrakon
  ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  // kırık çizgisi: ostrakonun sol kenarından çıkar, bacağın (inciğin) üstünden geçerek sahneyi böler ("kırık" vaadi görüntüde)
  const sh = lerp2(ank, kn, .55), start = [1090, 470], r = rng(9), pts = [start];
  const end = [sh[0] - 150, KD.fl - 10];
  const jag = (a, b, n) => { for (let i = 1; i <= n; i++) { const q = lerp2(a, b, i / n); pts.push(i === n ? b : [q[0] + (r() - .5) * 30, q[1] + (r() - .5) * 22]); } };
  jag(start, sh, 6); jag(sh, end, 4); // kırık kesin olarak inciğin üstünden geçer
  ctx.save(); ctx.lineJoin = 'miter'; ctx.lineCap = 'round';
  ctx.strokeStyle = 'rgba(240,215,180,.4)'; ctx.lineWidth = 8; ctx.beginPath(); poly(ctx, pts.map(([x, y]) => [x + 3, y + 3]), false); ctx.stroke();
  ctx.strokeStyle = '#2A140A'; ctx.lineWidth = 6; ctx.beginPath(); poly(ctx, pts, false); ctx.stroke();
  ctx.restore();
  ostrakon(ctx, 1480, 470, -.12);
  rozetFlat(ctx, '148,102,68'); // döşemenin rengi
  window.KAPAK_B_KIRIK = { ank, kn, sh };
}
function renderKapak(ctx, v) {
  const cp = STY_EPK.contourPx; STY_EPK.contourPx = 4.6; // son düzeltme: kapakta koyu ve kalın dış kontur (kontrast)
  const [which, mode] = (v || 'A:yazili').split(':');
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, CW, CH);
  if (which === 'A') kapakA(ctx); else kapakB(ctx);
  post(ctx, 0, { kapak: true });
  STY_EPK.contourPx = cp;
  if (mode === 'yazisiz') return;
  if (which === 'A') kapakText(ctx, [[[['ACIYA', SK.ivory]], 318], [[['GÜLÜMSEDİ', SK.gold]], 612]]);
  else kapakText(ctx, [[[['BELKİ', SK.ivory], ['HİÇ', OSTR.col]], 318], [[['OLMADI', SK.ivory]], 612]]);
}
