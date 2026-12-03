// Kapak B taslağı "KÖLE DEDİ. / AZAT ETTİ." (biçim: kuryenin eli, menü #59). 1920×1080'de çizilir, 1280×720'ye küçültülür.
// Kapak sistemi: yazı solda ve üstte Bebas (açık zeminde lacivert #101B33), figür sağda; tek vurgu AZAT = mühür kırmızısı (görüntüdeki tek doygun nesne).
// Kare: K planının (A01) tam açık hâli. Süre rozeti bölgesi (x 1440–1874, y 829–1034) boş ve düz.
'use strict';
const KAPAK = { fs: 300, x: 78, y1: 318, y2: 612 };
function renderKapak(ctx, v) {
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = '#000'; ctx.fillRect(0, 0, CW, CH);
  window.FIG_T = 0;
  sceneK(ctx, 0, true);
  post(ctx, 0, { cover: true });
  if (v !== 'yazisiz') {
    ctx.save(); baseView(ctx);
    ctx.font = `400 ${KAPAK.fs}px "Bebas Neue"`; ctx.textAlign = 'left'; ctx.textBaseline = 'alphabetic';
    ctx.shadowColor = 'rgba(243,234,215,.55)'; ctx.shadowBlur = 18;
    ctx.fillStyle = SK.navy; ctx.fillText('KÖLE DEDİ.', KAPAK.x, KAPAK.y1);
    ctx.fillStyle = SK.seal; ctx.fillText('AZAT', KAPAK.x, KAPAK.y2);
    const wA = ctx.measureText('AZAT ').width;
    ctx.fillStyle = SK.navy; ctx.fillText('ETTİ.', KAPAK.x + wA, KAPAK.y2);
    window.KAPAK_OLCU = { w1: ctx.measureText('KÖLE DEDİ.').width, w2: wA + ctx.measureText('ETTİ.').width, cap: ctx.measureText('K').actualBoundingBoxAscent };
    ctx.restore();
  }
}
