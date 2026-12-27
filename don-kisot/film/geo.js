// Parçalar: yol (düzleştirilmiş), kalın karton, silindir, koni, levha. Tasarım birimi = dünya birimi (1 ≈ insan boyunun yarısı değil; adam ~1.8).
class Yol { // y yukarı
  constructor() { this.h = []; this.c = null; }
  m(x, y) { this.c = [[x, y]]; this.h.push(this.c); return this; }
  l(x, y) { this.c.push([x, y]); return this; }
  q(a, b, x, y, n = 8) { const [p, r] = this.c[this.c.length - 1]; for (let i = 1; i <= n; i++) { const t = i / n, s = 1 - t; this.c.push([s*s*p + 2*s*t*a + t*t*x, s*s*r + 2*s*t*b + t*t*y]); } return this; }
  b(a, b, c, d, x, y, n = 12) { const [p, r] = this.c[this.c.length - 1]; for (let i = 1; i <= n; i++) { const t = i / n, s = 1 - t; this.c.push([s*s*s*p + 3*s*s*t*a + 3*s*t*t*c + t*t*t*x, s*s*s*r + 3*s*s*t*b + 3*s*t*t*d + t*t*t*y]); } return this; }
  daire(x, y, rx, ry = rx, a0 = 0, a1 = Math.PI * 2, n = 32) { const v = []; for (let i = 0; i < n; i++) { const a = a0 + (a1 - a0) * i / (a1 - a0 >= 6.28 ? n : n - 1); v.push([x + Math.cos(a) * rx, y + Math.sin(a) * ry]); } this.c = v; this.h.push(v); return this; }
  kutu(x, y, w, h, r = 0) { if (!r) return this.m(x, y).l(x + w, y).l(x + w, y + h).l(x, y + h); return this.m(x + r, y).l(x + w - r, y).q(x + w, y, x + w, y + r, 4).l(x + w, y + h - r).q(x + w, y + h, x + w - r, y + h, 4).l(x + r, y + h).q(x, y + h, x, y + h - r, 4).l(x, y + r).q(x, y, x + r, y, 4); }
  // yumuşak kapalı eğri: noktalardan geçen Catmull-Rom; köşe istenen nokta [x,y,1]
  egri(ps, n = 7) { const N = ps.length, v = []; for (let i = 0; i < N; i++) { const p1 = ps[i], p2 = ps[(i + 1) % N], p0 = p1[2] ? p1 : ps[(i - 1 + N) % N], p3 = p2[2] ? p2 : ps[(i + 2) % N]; for (let k = 0; k < n; k++) { const t = k / n, t2 = t * t, t3 = t2 * t; v.push([0, 1].map(j => .5 * (2 * p1[j] + (p2[j] - p0[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (3 * p1[j] - p0[j] - 3 * p2[j] + p3[j]) * t3))); } } this.c = v; this.h.push(v); return this; }
  kes(rast, gen = .02) { // makas izi: kenara çok hafif kırıklık
    this.h = this.h.map(v => v.map(([x, y], i) => [x + (rast() - .5) * gen, y + (rast() - .5) * gen])); return this; }
  iz(c) { for (const v of this.h) { v.forEach(([x, y], i) => i ? c.lineTo(x, y) : c.moveTo(x, y)); c.closePath(); } return c; }
  sinir() { let a = 1e9, b = 1e9, c = -1e9, d = -1e9; for (const v of this.h) for (const [x, y] of v) { a = Math.min(a, x); b = Math.min(b, y); c = Math.max(c, x); d = Math.max(d, y); } return [a, b, c, d]; }
}
const alanI = v => { let s = 0; for (let i = 0, n = v.length; i < n; i++) { const [a, b] = v[i], [c, d] = v[(i + 1) % n]; s += a * d - c * b; } return s / 2; };
const ic = (p, v) => { let r = false; for (let i = 0, j = v.length - 1; i < v.length; j = i++) if ((v[i][1] > p[1]) !== (v[j][1] > p[1]) && p[0] < (v[j][0] - v[i][0]) * (p[1] - v[i][1]) / (v[j][1] - v[i][1]) + v[i][0]) r = !r; return r; };
// karton: ön yüz +z. boyut: doku çözünürlüğü (px/birim). ciz(c, sinir) tasarım koordinatında çizer.
function karton(yol, { kalin = .03, renk: rk = '#c9a36a', boya = null, px = 220, pay = 0, ...sec } = {}) {
  const S = yol.sinir(), [x0, y0, x1, y1] = S, w = x1 - x0, h = y1 - y0, v = [], ix = [], t = kalin / 2;
  const dis = [], del = []; for (const c of yol.h) { let d = 0; for (const o of yol.h) if (o !== c && ic(c[0], o)) d++; (d % 2 ? del : dis).push(c); }
  const uv = ([x, y]) => [(x - x0) / w, (y1 - y) / h];
  for (const d0 of dis) {
    const d = alanI(d0) < 0 ? [...d0].reverse() : d0, dl = del.filter(q => ic(q[0], d)).map(q => alanI(q) > 0 ? [...q].reverse() : q);
    const duz = [], dk = []; [d, ...dl].forEach((c, i) => { if (i) dk.push(duz.length / 2); c.forEach(p => duz.push(p[0], p[1])); });
    const u = earcut(duz, dk), nn = duz.length / 2;
    for (const z of [1, -1]) { const b = v.length / 9; for (let i = 0; i < nn; i++) { const p = [duz[2*i], duz[2*i+1]]; v.push(p[0], p[1], z * t, 0, 0, z, ...uv(p), 0); } for (let i = 0; i < u.length; i += 3) z > 0 ? ix.push(b + u[i], b + u[i+1], b + u[i+2]) : ix.push(b + u[i], b + u[i+2], b + u[i+1]); }
    if (kalin > 0) for (const c of [d, ...dl]) for (let i = 0; i < c.length; i++) { const p = c[i], q = c[(i + 1) % c.length], l = Math.hypot(q[0] - p[0], q[1] - p[1]) || 1, n = [(q[1] - p[1]) / l, -(q[0] - p[0]) / l], b = v.length / 9; for (const [P, z] of [[p, t], [q, t], [q, -t], [p, -t]]) v.push(P[0], P[1], z, n[0], n[1], 0, ...uv(P), 1); ix.push(b, b + 2, b + 1, b, b + 3, b + 2); }
  }
  const o = { ...Motor.orgu(v, ix), S, dokuOlcek: -(sec.lif ?? .55), ...sec };
  if (boya) { const k = Math.min(px, 2048 / Math.max(w, h)), cv = new OffscreenCanvas(Math.max(4, Math.ceil(w * k)), Math.max(4, Math.ceil(h * k))), c = cv.getContext('2d'); c.fillStyle = rk; c.fillRect(0, 0, cv.width, cv.height); c.setTransform(cv.width / w, 0, 0, -cv.height / h, -x0 * cv.width / w, y1 * cv.height / h); c.lineJoin = c.lineCap = 'round'; boya(c, S); o.tex = Motor.doku(cv); }
  else o.tint = renk(rk);
  return o;
}
function donelKabuk(prof, { n = 40, boya = null, renk: rk = '#e9dfc8', tw = 1024, th = 512, a0 = 0, a1 = Math.PI * 2, ...sec } = {}) { // prof: [[r,y],...] aşağıdan yukarı; açı 0 = +z (kameraya)
  const v = [], ix = [], L = []; let s = 0; prof.forEach((p, i) => { if (i) s += Math.hypot(p[0] - prof[i-1][0], p[1] - prof[i-1][1]); L.push(s); });
  for (let j = 0; j < prof.length - 1; j++) { const [r0, y0] = prof[j], [r1, y1] = prof[j+1], l = Math.hypot(r1 - r0, y1 - y0) || 1, nr = (y1 - y0) / l, ny = (r0 - r1) / l, b = v.length / 9; for (let i = 0; i <= n; i++) { const u = i / n, a = a0 + (a1 - a0) * u - Math.PI * (a1 - a0 >= 6.28 ? 1 : 0), S = Math.sin(a), C = Math.cos(a); for (const [r, y, k] of [[r0, y0, L[j]], [r1, y1, L[j+1]]]) v.push(r * S, y, r * C, nr * S, ny, nr * C, u, 1 - k / s, 0); } for (let i = 0; i < n; i++) { const q = b + i * 2; ix.push(q, q + 2, q + 1, q + 1, q + 2, q + 3); } }
  const o = { ...Motor.orgu(v, ix), dokuOlcek: .55, ...sec }; if (boya) { const cv = new OffscreenCanvas(tw, th), c = cv.getContext('2d'); c.fillStyle = rk; c.fillRect(0, 0, tw, th); boya(c, tw, th); o.tex = Motor.doku(cv); } else o.tint = renk(rk); return o;
}
// arazi: yükseklik işlevi f(x,z); üçgen yüzleri düz bırakılır, katlanmış kâğıt gibi görünür
function arazi(f, [x0, x1, nx], [z0, z1, nz], sec = {}) { const v = [], ix = [], r = tohum(sec.tohum || 5), px = (i, j) => { const q = i > 0 && i < nx && j > 0 && j < nz ? .33 : 0, a = r(), b = r(); return [kar(x0, x1, (i + (a - .5) * q * 2) / nx), kar(z0, z1, (j + (b - .5) * q * 2) / nz)]; }; const g = []; for (let j = 0; j <= nz; j++) for (let i = 0; i <= nx; i++) { const [x, z] = px(i, j); g.push([x, f(x, z), z]); }
  const uc = (a, b, c) => { const n = V.birim(V.capraz(V.cik(b, a), V.cik(c, a))), k = v.length / 9, R = r() * .55; [a, b, c].forEach((p, i) => v.push(...p, ...n, i === 0 ? 1 : 0, i === 1 ? 1 : 0, R)); ix.push(k, k + 1, k + 2); };
  for (let j = 0; j < nz; j++) for (let i = 0; i < nx; i++) { const a = g[j*(nx+1)+i], b = g[j*(nx+1)+i+1], c = g[(j+1)*(nx+1)+i], d = g[(j+1)*(nx+1)+i+1]; if (r() < .5) { uc(a, c, b); uc(b, c, d); } else { uc(a, c, d); uc(a, d, b); } } const o = { ...Motor.orgu(v, ix), dokuOlcek: .3, kat: .7, ...sec }; if (sec.renk) o.tint = renk(sec.renk); return o; }

// bükülebilir levha (sayfa): x 0..w, y 0..h
function levha(w, h, nx = 16, ny = 2, sec = {}) { const v = [], ix = []; for (let j = 0; j <= ny; j++) for (let i = 0; i <= nx; i++) v.push(w * i / nx, h * j / ny, 0, 0, 0, 1, i / nx, 1 - j / ny, 0); for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { const a = j * (nx + 1) + i, b = a + 1, c = a + nx + 1, d = c + 1; ix.push(a, b, d, a, d, c); } const o = { ...Motor.orgu(v, ix), dokuOlcek: -.55, ...sec }; if (sec.renk) o.tint = renk(sec.renk); if (sec.boya) { const k = sec.px || 200, cv = new OffscreenCanvas(Math.ceil(w * k), Math.ceil(h * k)), c = cv.getContext('2d'); c.fillStyle = sec.zemin || '#eee6d3'; c.fillRect(0, 0, cv.width, cv.height); c.setTransform(k, 0, 0, -k, 0, h * k); sec.boya(c, w, h); o.tex = Motor.doku(cv); o.tint = [1, 1, 1]; } return o; }
