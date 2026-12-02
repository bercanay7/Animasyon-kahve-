// Kapak taslakları (1920×1080'de çizilir, 1280×720'ye küçültülür). Kapak sistemi: yazı sol üstte Bebas fildişi, figür sağda,
// tek vurgu kelimesi görüntüdeki tek renkli nesnenin renginde. Süre rozeti bölgesi (1920 ölçeğinde x 1440–1875, y 830–1035) boş ve düz koyu.
// A "ACIYA / GÜLÜMSEDİ" (A, B'yi etkiliyor): kanca sahnesi; efendinin yüzü kadraj dışında, bileğinde altın halka; vurgu GÜLÜMSEDİ altın.
// B "BELKİ HİÇ / OLMADI" (yırtık yüzey): A'nın sahnesi kırık bir vazo yüzeyi gibi bastırılmış; kırığın içinde beyaz zemin üstünde Suda'nın satırı ΥΠΟ ΡΕΥΜΑΤΟΣ.
'use strict';
const KAPAK = { fs: 300, x: 78 };
function kapakText(ctx, lines) { // lines: [[ [söz, renk], ... ], y]
  ctx.save(); baseView(ctx);
  ctx.font = `400 ${KAPAK.fs}px "Bebas Neue"`; ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic';
  ctx.shadowColor = 'rgba(0,0,0,.7)'; ctx.shadowBlur = 26;
  const ol = { lines: [] };
  for (const [words, y] of lines) { let x = KAPAK.x; for (const [w, c] of words) { ctx.fillStyle = c; ctx.fillText(w, x, y); x += ctx.measureText(w + ' ').width; } ol.lines.push(x); }
  ol.cap = ctx.measureText('A').actualBoundingBoxAscent;
  window.KAPAK_OLCU = ol;
  ctx.restore();
}
function rozetDark(ctx) {
  const g = ctx.createRadialGradient(1690, 1110, 120, 1690, 1110, 600); g.addColorStop(0, 'rgba(14,10,8,.97)'); g.addColorStop(.55, 'rgba(14,10,8,.85)'); g.addColorStop(1, 'rgba(14,10,8,0)');
  ctx.fillStyle = g; ctx.fillRect(1000, 480, 1000, 700);
}
// kanca sahnesi kapak kadrajında: köle sağda, bacağı sola uzanır; efendinin iki kolu alttan (omuzları kadrajın altında), yüzü kadraj dışında
function kapakScene(ctx, o = {}) {
  const P = kPose(0, true);
  baseView(ctx);
  epkGlaze(ctx, { x: 1350, y: 520, r: 1200 });
  ctx.fillStyle = '#17110E'; ctx.fillRect(-400, KD.fl, 2800, 600);
  const pre = kSetup(ctx, 0, P, { x: 1460, still: true });
  const hp = headPt(ctx, pre.J, pre.M, [3, -6]);
  const sh = [[pre.ank[0] - 360, pre.ank[1] + 120], [pre.ank[0] - 330, pre.ank[1] + 40]];
  const R = kDraw(ctx, 0, P, { x: 1460, still: true, blink: 0, faceW: 1.6, armS: 13.5, sh, darkR: 300, tintS: 'rgba(16,11,9,.34)', lightS: { x: hp[0] - 40, y: hp[1] + 10, r: 260, c: 'rgba(255,200,140,A)', a: .62 } }); // tek odak: yüz (gülümseme) en parlak; beden ve bacak gölgede
  return R;
}
function renderKapak(ctx, v) {
  const [which, mode] = (v || 'A:yazili').split(':');
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, CW, CH);
  if (which === 'A') {
    kapakScene(ctx);
    baseView(ctx); rozetDark(ctx);
    post(ctx, 0, {});
    if (mode !== 'yazisiz') kapakText(ctx, [[[['ACIYA', SK.ivory]], 318], [[['GÜLÜMSEDİ', SK.gold]], 612]]);
    return;
  }
  // B: A'nın sahnesi (bastırılmış, soğuk) + kırık; kırığın içinde beyaz zemin ve Yunanca satır
  kapakScene(ctx);
  baseView(ctx); ctx.fillStyle = 'rgba(14,12,14,.62)'; ctx.fillRect(0, 0, W, H);
  // yırtık: sahnenin üstünde çapraz, kenarları dişli bir yarık (düz levha/pankart okunmasın); bacağın üstünden geçer. İçinde beyaz zemin ve Suda'nın satırı
  const cx = 1300, cy = 610, ang = -.26, Lh = 470, Wh = 200, rr = rng(43), up = [], dn = [];
  for (let i = 0; i <= 26; i++) { const u = -1 + 2 * i / 26, x = u * Lh, tw = Wh * (1 - .35 * u * u);
    up.push([x + (rr() - .5) * 18, -tw * .5 - (i % 2 ? 14 : 0) * rr()]); dn.push([x + (rr() - .5) * 18, tw * .5 + (i % 2 ? 0 : 14) * rr()]); }
  const loc = up.concat(dn.reverse()), pts = loc.map(([x, y]) => [cx + x * Math.cos(ang) - y * Math.sin(ang), cy + x * Math.sin(ang) + y * Math.cos(ang)]);
  ctx.save(); ctx.beginPath(); poly(ctx, pts.map(([x, y]) => [x + 8, y + 10])); ctx.fillStyle = 'rgba(0,0,0,.5)'; ctx.fill(); ctx.restore();
  ctx.save(); ctx.beginPath(); poly(ctx, pts); ctx.lineWidth = 22; ctx.strokeStyle = 'rgba(214,190,160,.9)'; ctx.stroke(); ctx.lineWidth = 8; ctx.strokeStyle = SK.clayD; ctx.stroke(); ctx.clip(); // yırtığın lifli açık kenarı + kil kesit
  ctx.fillStyle = SK.cream; ctx.fillRect(0, 0, W, H);
  const g = ctx.createRadialGradient(cx, cy, 0, cx, cy, 520); g.addColorStop(0, 'rgba(255,250,236,.5)'); g.addColorStop(1, 'rgba(170,140,100,.35)'); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H);
  // Suda: ὑπὸ ῥεύματος ('akıntı / romatizma yüzünden') — büyük harf dipinto, kırmızı toprak boya, yarığın doğrultusunda
  ctx.translate(cx, cy); ctx.rotate(ang);
  dipinto(ctx, 'ΥΠΟ ΡΕΥΜΑΤΟΣ', -380, -34, 68, { col: '#B5532F', align: 'left', p: 1, w: .12, ls: .25, seed: 3 });
  ctx.restore();
  ctx.beginPath(); poly(ctx, pts); ctx.lineWidth = 3; ctx.strokeStyle = SK.ink; ctx.stroke();
  rozetDark(ctx);
  post(ctx, 0, {});
  if (mode !== 'yazisiz') kapakText(ctx, [[[['BELKİ', SK.ivory], ['HİÇ', '#D2693F']], 318], [[['OLMADI', SK.ivory]], 612]]);
}
