// main.js (Dune Mesihi K3; ran/lib/main.js'ten uyarlandı): ?v=G|O|Y|K|klip &t=sn. render=1 ile yalnız window.renderFrame.
// Kapak yazısı WebGL birleştiricisine girmez (kâğıt lifi yazıyı benekliyordu): üstteki 2D tuvale (#ust) keskin çizilir.
'use strict';
const Q = new URLSearchParams(location.search);
const CV = document.getElementById('c'), COMP = INKC.makeComp(CV), LA = INKC.layerSet();
const GL = CV.getContext('webgl2'), UST = document.getElementById('ust').getContext('2d');
window.FPS = 30; window.DUR = 15;
const VIEW = Q.get('v') || 'G';
window.OLC = { cizim: 0, birlestir: 0 };
function yaziCiz() {
  UST.clearRect(0, 0, 1920, 1080);
  const K = window.KAPAK_YAZI; if (!K || VIEW !== 'K') return;
  const px = +(Q.get('px') || 290);
  UST.font = px + 'px "Bebas Neue"'; UST.letterSpacing = '3px'; UST.textBaseline = 'alphabetic';
  K.satir.forEach(([s, col], i) => {
    UST.shadowColor = 'rgba(0,0,0,.7)'; UST.shadowBlur = 22;
    UST.fillStyle = col === 'BLUE' ? (Q.get('mavi') || `rgb(${DC.BLUE})`) : col;
    UST.fillText(s, K.x, K.y + i * px * .94);
  });
  window.YAZI_GENISLIK = K.satir.map(([s]) => UST.measureText(s).width);
}
function renderFrame(t) {
  const a = performance.now();
  LA.clear(); cam(LA);
  let o = {}; try { o = VIEWS[VIEW](LA, t) || {}; } catch (e) { console.log('[' + VIEW + '] ' + e.message + ' ' + e.stack); }
  const b = performance.now();
  COMP(LA, null, o); const px = new Uint8Array(4); GL.readPixels(0, 0, 1, 1, GL.RGBA, GL.UNSIGNED_BYTE, px);
  const c = performance.now();
  window.OLC = { cizim: b - a, birlestir: c - b };
  yaziCiz();
  return CV;
}
window.renderFrame = renderFrame; window.render = renderFrame;
window.ready = (async () => {
  const TR = 'AaĞğİıŞşÖöÜüÇçÂâ“”’…–·.';
  for (const f of ['400 40px "Bebas Neue"', '600 40px "Cormorant Garamond"', 'italic 500 40px "Cormorant Garamond"']) await document.fonts.load(f, TR);
  return true;
})();
window.ready.then(() => { renderFrame(+Q.get('t') || 0); window.READY = true; });
