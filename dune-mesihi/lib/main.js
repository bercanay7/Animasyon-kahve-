// main.js (Dune Mesihi; ran/lib/main.js'ten): render=1 ile yalnız window.renderFrame; yoksa canlı önizleme (?t= ?still).
// window.OLC: son karenin çizim / birleştirme süresi (ms).
'use strict';
const Q = new URLSearchParams(location.search);
const CV = document.getElementById('c'), COMP = INKC.makeComp(CV), LA = INKC.layerSet(), GL = CV.getContext('webgl2');
window.FPS = 30; window.OLC = { cizim: 0, birlestir: 0 };
function renderFrame(t) {
  const a = performance.now();
  LA.clear(); cam(LA);
  const i = shotAt(t), st = shotState(i, t);
  let o = {}; try { o = SHOTS[i].fn(LA, st) || {}; } catch (e) { console.log('[plan ' + SHOTS[i].id + '] ' + e.message); }
  const b = performance.now();
  COMP(LA, null, o); const px = new Uint8Array(4); GL.readPixels(0, 0, 1, 1, GL.RGBA, GL.UNSIGNED_BYTE, px);
  window.OLC = { cizim: b - a, birlestir: performance.now() - b, plan: SHOTS[i].id };
  return CV;
}
window.renderFrame = renderFrame; window.render = renderFrame;
window.PLANLAR = () => { shotAt(0); return SHOTS.map((s, i) => ({ id: s.id, at: s.at, end: SHOTS[i + 1] ? SHOTS[i + 1].at : window.DUR })); };
window.ready = (async () => {
  const TR = 'AaĞğİıŞşÖöÜüÇçÂâ“”’…–·0123456789';
  for (const f of ['400 40px "Bebas Neue"', '600 40px "Cormorant Garamond"', 'italic 500 40px "Cormorant Garamond"', '500 40px "Cormorant Garamond"']) await document.fonts.load(f, TR);
  return true;
})();
if (!Q.has('render')) window.ready.then(() => {
  if (Q.has('still')) { renderFrame(+Q.get('t') || 0); window.READY = true; return; }
  const t0 = performance.now() / 1000 - (+Q.get('t') || 0);
  const loop = () => { renderFrame(performance.now() / 1000 - t0); requestAnimationFrame(loop); }; loop();
});
else window.ready.then(() => { window.READY = true; });
