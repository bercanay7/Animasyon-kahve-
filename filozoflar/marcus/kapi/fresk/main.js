// Marcus fresk kapısı. Kare döngüsü: index.html?t=…&mb=… tek kare çizer; window.renderAt(t, mb) ve window.READY (render betiği için).
// Hareket bulanıklığı: 180° obtüratör, kare süresinin yarısında mb alt kare; alt kareler plan sınırını aşmaz.
'use strict';
const cv = document.getElementById('c'), ctx = cv.getContext('2d');
cv.width = CW; cv.height = CH;
const FPS = 30;
const acc = makeCanvas(CW, CH), accx = acc.getContext('2d');
function renderSub(t) {
  window.FIG_T = t;
  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over';
  ctx.fillStyle = '#E9DCC0'; ctx.fillRect(0, 0, CW, CH);
  return drawScene(ctx, t);
}
function renderAt(t, mb = 1) {
  const fi = Math.round(t * FPS);
  if (Qs.get('kapak')) { renderKapak(ctx, Qs.get('kapak')); return cv; }
  let info;
  if (mb <= 1) info = renderSub(t);
  else {
    const p = ZAMAN.plan(t) || { t0: t - 1, t1: t + 1 }, lo = p.t0, hi = p.t1 - 1e-4, dt = 1 / FPS * .5;
    accx.setTransform(1, 0, 0, 1, 0, 0); accx.globalAlpha = 1; accx.globalCompositeOperation = 'source-over';
    for (let i = 0; i < mb; i++) {
      const r = renderSub(clamp(t + dt * (i / mb - .5), lo, hi)); if (i === mb >> 1) info = r;
      accx.globalAlpha = 1 / (i + 1); accx.drawImage(cv, 0, 0);
    }
    ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.drawImage(acc, 0, 0);
  }
  post(ctx, fi, info || {});
  return cv;
}
window.renderAt = renderAt;
window.READY = false;
(async () => {
  ZAMAN.kur();
  await document.fonts.load('400 100px "Bebas Neue"', 'KENDİNE YAZDI ADLARINI BİLMEK İSTEMEDİ');
  buildTextures(); buildPlaster();
  window.PLANLAR = ZAMAN.planlar.map(p => ({ id: p.id, olcek: p.olcek, t0: p.t0, t1: p.t1 })); window.KLIP = ZAMAN.klip;
  window.READY = true;
  if (Qs.has('t') || Qs.has('kapak')) renderAt(+Qs.get('t') || 0, +Qs.get('mb') || 1);
})();
