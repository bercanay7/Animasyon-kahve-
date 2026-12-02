// Kapak A taslağı (1920×1080'de çizilir, 1280×720'ye küçültülür). Kapak sistemi: yazı sol üstte Bebas fildişi, figür sağda,
// tek vurgu kelimesi ("KAÇMADI.") kâsenin renginde; kâse karenin tek sıcak ve en parlak nesnesi; zemin soğuk alacakaranlık.
// Süre rozeti bölgesi (1920 ölçeğinde x 1440–1875, y 830–1035) boş ve düz koyu.
'use strict';
const KAPAK = { fs: 300, x: 78, y1: 318, y2: 612, cup: [1262, 826], cw: 470 };
function renderKapak(ctx, v) {
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, CW, CH);
  baseView(ctx);
  // soğuk alacakaranlık: üstte mavimsi kara sır, figürün arkasında hafif soğuk açıklık (baş arkasında halka/ışık yok)
  nightGlaze(ctx, { x: 1500, y: 760, r: 1100, cool: 'rgba(48,66,98,.55)' });
  const K = KAPAK, cup = K.cup, cw = K.cw;
  // Sokrates: oturur, sola (kâseye/yazıya) bakar; kâseyi önünde düz tutar (dudağa gitmez)
  const fS = { x: 1800, y: 1130, s: 21, dir: -1, sty: STY.red, lk: LK_SOK, seed: 5, idle: 0, still: true, noFarArm: true, faceW: 1.25, extra: drape(LK_SOK.himCol),
    p: { torso: .1, neck: .06, head: .12, hipN: 1.5, knN: 1.5, hipF: 1.4, knF: 1.4, handN: 'fist', blink: 0, mouthFlat: true, eyeWide: .15, scowl: .2, breath: 0 },
    ik: { hN: [cup[0] + 24, cup[1] - 4] } };
  ctx.save(); ctx.globalCompositeOperation = 'lighter'; glow(ctx, cup[0], cup[1] - 90, 360, 'rgba(255,150,60,.2)'); ctx.restore();
  kylix(ctx, cup[0], cup[1], cw, { hi: 1.2 });
  shadedFigure(ctx, fS, { tint: 'rgba(16,22,36,.42)', light: { x: cup[0] + 80, y: cup[1] - 120, r: 420, c: 'rgba(255,170,90,A)', a: .3 } });
  // rozet köşesi: düz koyu (figürün alt gövdesi karanlığa iner)
  const g = ctx.createRadialGradient(1690, 1100, 120, 1690, 1100, 560); g.addColorStop(0, 'rgba(8,9,12,.97)'); g.addColorStop(.55, 'rgba(8,9,12,.85)'); g.addColorStop(1, 'rgba(8,9,12,0)');
  ctx.fillStyle = g; ctx.fillRect(1000, 500, 1000, 700);
  // kâse yeniden: rozet kararmasının üstünde kalsın diye değil; kâse rozet bölgesinin dışında (x < 1440)
  post(ctx, 0, {});
  if (v !== 'yazisiz') {
    ctx.save(); baseView(ctx);
    ctx.font = `400 ${K.fs}px "Bebas Neue"`; ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic';
    ctx.shadowColor = 'rgba(0,0,0,.65)'; ctx.shadowBlur = 26;
    ctx.fillStyle = '#F3EAD7'; ctx.fillText('KAÇABİLİRDİ.', K.x, K.y1);
    ctx.fillStyle = SK.cup; ctx.fillText('KAÇMADI.', K.x, K.y2);
    window.KAPAK_OLCU = { w1: ctx.measureText('KAÇABİLİRDİ.').width, w2: ctx.measureText('KAÇMADI.').width, cap: ctx.measureText('K').actualBoundingBoxAscent };
    ctx.restore();
  }
}
