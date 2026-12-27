// Ortak dokular: kâğıt lifi (rg eğim, b yoğunluk, a tane) ve basılı harf sayfası (romanın 1605 metni, kamu malı)
function kagitDoku(N = 1024) {
  const r = tohum(91), h = new Float32Array(N * N), w = (i) => (i + N) % N;
  // çok ölçekli, dikişsiz gürültü
  for (const [k, g] of [[8, .30], [32, .22], [128, .26], [256, .3]]) { const s = N / k, a = new Float32Array(k * k).map(() => r() - .5); for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const fx = x / s, fy = y / s, i = fx | 0, j = fy | 0, u = yum(fx - i), v = yum(fy - j), q = (i, j) => a[(j % k) * k + i % k]; h[y * N + x] += g * kar(kar(q(i, j), q(i + 1, j), u), kar(q(i, j + 1), q(i + 1, j + 1), u), v); } }
  // lifler
  for (let i = 0; i < 5200; i++) { let x = r() * N, y = r() * N, a = r() * 6.28, b = (r() - .4) * .34, n = 10 + r() * 46; for (let k = 0; k < n; k++) { h[w(y | 0) * N + w(x | 0)] += b * Math.sin(k / n * 3.14); x += Math.cos(a); y += Math.sin(a); a += (r() - .5) * .25; } }
  const v = new Uint8Array(N * N * 4); for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const i = y * N + x, dx = h[y * N + w(x + 1)] - h[y * N + w(x - 1)], dy = h[w(y + 1) * N + x] - h[w(y - 1) * N + x]; v[i*4] = kis(.5 + dx * 1.1) * 255; v[i*4+1] = kis(.5 + dy * 1.1) * 255; v[i*4+2] = kis(.5 + h[i] * .62) * 255; v[i*4+3] = r() * 255; }
  return Motor.doku({ veri: v, w: N, h: N }, { tekrar: true });
}
function harfDoku(metin, N = 2048) { // r: mürekkep, g: çıkış sırası (satır satır, kelime kelime), b: rastgele
  const cv = new OffscreenCanvas(N, N), c = cv.getContext('2d', { willReadFrequently: true }), r = tohum(7); c.fillStyle = '#000'; c.fillRect(0, 0, N, N); const bo = 46, sat = N / 40; c.font = `600 ${bo}px "EB Garamond", serif`; c.textBaseline = 'alphabetic';
  const kl = metin.split(/\s+/).filter(Boolean); let k = 0; c.globalCompositeOperation = 'lighter';
  for (let j = 0; j < 40; j++) { let x = 0; const y = (j + .74) * sat; const sr = []; let top = 0; while (top < N * .97 && k < kl.length * 4) { const s = kl[k++ % kl.length], w = c.measureText(s).width; if (top + w > N) { k--; break; } sr.push([s, w]); top += w + 13; } const bos = (N - sr.reduce((a, b) => a + b[1], 0)) / sr.length; for (const [s, w] of sr) { const g = Math.floor(hash(j * 31.7 + x) * 200 + 30), b = Math.floor(r() * 255); c.fillStyle = `rgb(255,0,0)`; c.fillText(s, x + bos / 2, y); c.fillStyle = `rgb(0,${g},${b})`; c.fillRect(x, j * sat, w + bos, sat); x += w + bos; } }
  return Motor.doku(cv, { tekrar: true });
}
// kâğıt üstüne kâğıt: kendi küçük gölgesi olan katman (tuvalde, tasarım koordinatında; y yukarı)
function kat(c, yol, dolgu, { g = .035, k = .34, kenar = .30, cizgi = 0 } = {}) { c.save(); const m = c.getTransform(), s = Math.abs(m.a); c.shadowColor = `rgba(30,16,8,${k})`; c.shadowBlur = g * s * 1.3; c.shadowOffsetX = g * s * .55; c.shadowOffsetY = g * s * .8; c.beginPath(); yol.iz(c); c.fillStyle = dolgu; c.fill('evenodd'); c.shadowColor = 'transparent'; if (kenar) { c.save(); c.clip('evenodd'); c.lineWidth = g * .55; c.strokeStyle = `rgba(255,244,220,${kenar})`; c.beginPath(); yol.iz(c); c.stroke(); c.restore(); } if (cizgi) { c.lineWidth = cizgi; c.strokeStyle = 'rgba(48,28,16,.75)'; c.beginPath(); yol.iz(c); c.stroke(); } c.restore(); }
const Y = () => new Yol();
const kalem = (c, ps, w = .012, r = 'rgba(56,34,20,.8)') => { c.beginPath(); ps.forEach(([x, y], i) => i ? c.lineTo(x, y) : c.moveTo(x, y)); c.lineWidth = w; c.strokeStyle = r; c.stroke(); };
