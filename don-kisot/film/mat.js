const SAHNE = {}, KURUCU = {};
// Küçük matris ve yardımcılar (sütun öncelikli 4×4, WebGL düzeni)
const M = {
  bir: () => [1,0,0,0, 0,1,0,0, 0,0,1,0, 0,0,0,1],
  carp(a, b) { const o = new Array(16); for (let c = 0; c < 4; c++) for (let r = 0; r < 4; r++) o[c*4+r] = a[r]*b[c*4] + a[4+r]*b[c*4+1] + a[8+r]*b[c*4+2] + a[12+r]*b[c*4+3]; return o; },
  zincir(...m) { return m.reduce((a, b) => M.carp(a, b)); },
  yer: (x, y, z) => [1,0,0,0, 0,1,0,0, 0,0,1,0, x,y,z,1],
  olcek: (x, y = x, z = x) => [x,0,0,0, 0,y,0,0, 0,0,z,0, 0,0,0,1],
  dx(a) { const c = Math.cos(a), s = Math.sin(a); return [1,0,0,0, 0,c,s,0, 0,-s,c,0, 0,0,0,1]; },
  dy(a) { const c = Math.cos(a), s = Math.sin(a); return [c,0,-s,0, 0,1,0,0, s,0,c,0, 0,0,0,1]; },
  dz(a) { const c = Math.cos(a), s = Math.sin(a); return [c,s,0,0, -s,c,0,0, 0,0,1,0, 0,0,0,1]; },
  bak(e, h, u = [0, 1, 0]) {
    const z = V.birim(V.cik(e, h)), x = V.birim(V.capraz(u, z)), y = V.capraz(z, x);
    return [x[0],y[0],z[0],0, x[1],y[1],z[1],0, x[2],y[2],z[2],0, -V.nokta(x,e),-V.nokta(y,e),-V.nokta(z,e),1];
  },
  mercek(fov, en, n, f) { const t = 1/Math.tan(fov/2); return [t/en,0,0,0, 0,t,0,0, 0,0,(f+n)/(n-f),-1, 0,0,2*f*n/(n-f),0]; },
  dik(l, r, b, t, n, f) { return [2/(r-l),0,0,0, 0,2/(t-b),0,0, 0,0,-2/(f-n),0, -(r+l)/(r-l),-(t+b)/(t-b),-(f+n)/(f-n),1]; },
  nokta(m, p) { const w = m[3]*p[0]+m[7]*p[1]+m[11]*p[2]+m[15]; return [0,1,2].map(i => (m[i]*p[0]+m[4+i]*p[1]+m[8+i]*p[2]+m[12+i]) / w); },
};
const V = {
  top: (a, b) => a.map((x, i) => x + b[i]), cik: (a, b) => a.map((x, i) => x - b[i]), kat: (a, k) => a.map(x => x * k),
  nokta: (a, b) => a[0]*b[0]+a[1]*b[1]+a[2]*b[2], boy: a => Math.hypot(...a), birim: a => { const l = Math.hypot(...a) || 1; return a.map(x => x / l); },
  capraz: (a, b) => [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]],
  kar: (a, b, u) => a.map((x, i) => x + (b[i] - x) * u),
};
const kis = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const ara = (a, b, t) => kis((t - a) / (b - a));
const yum = u => { u = kis(u); return u * u * (3 - 2 * u); };
const yumc = u => { u = kis(u); return u * u * u * (u * (6 * u - 15) + 10); };
const cik = u => 1 - Math.pow(1 - kis(u), 3), gir = u => Math.pow(kis(u), 3);
const yay = u => { u = kis(u); return 1 + Math.pow(2, -9 * u) * Math.sin((u * 7.2 - .75) * Math.PI * .66) * (u < 1 ? 1 : 0); };
const kar = (a, b, u) => a + (b - a) * u;
const DER = Math.PI / 180;
// tohumlu gürültü: her işçide aynı kare
const tohum = s => { s = (s * 2654435761) >>> 0; return () => { s = (s + 0x6D2B79F5) >>> 0; let t = s; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; }; };
const hash = n => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
const gur = x => { const i = Math.floor(x), f = x - i, u = f * f * (3 - 2 * f); return kar(hash(i), hash(i + 1), u) * 2 - 1; };
const renk = h => { h = h.replace('#', ''); return [0, 2, 4].map(i => Math.pow(parseInt(h.substr(i, 2), 16) / 255, 2.2)); };
