// Hipodrom 3B üslup kapısı (merkez, 13 Aralık): aynı plan iki biçimde yan yana. A: bugünkü 2B tepe (P007a, v8). B: three.js mimari + 2B kâğıt kalabalık ve kümeler, 10 sn hareket.
// B'nin eylemleri P007a ile aynı sırada: `Hipodrom'da` duman çekilir (1,5), `binlerce` (2,8: tribün kalabalığı koyulaşır), `ölecek` (4,0: tek küme kaldırılır, taban izi). Sessiz.
'use strict';
const fT = t => (RESSAM && RESSAM.pozT ? RESSAM.pozT(t) : t);
const ey = (st, ad, d = .5, e) => EY({ ...st, t: fT(st.t) }, ad, d, e);
const SABIT = [['lt:0', { x: 960, y: 540, z: 1 }], ['lt:20', { x: 960, y: 540, z: 1 }]];

// A: 2B (v8 kanca P007a'nın kısaltılmış kopyası)
const KUMELER2 = (() => { const r = rng(5), out = []; for (let i = 0; i < 12; i++) { const x = 440 + (i % 6) * 190 + (r() - .5) * 60, y = 470 + Math.floor(i / 6) * 270 + (r() - .5) * 30; if (Math.abs(x - 900) < 120 && y > 650) continue; out.push(HIPO.kume(x, y, 5 + Math.floor(r() * 4), 10, 50 + i)); } return out; })();
plan('A2B', 0, 'genis', (R, st) => { const t = st.t;
  R.havuz(760, 420, 1100, { kar: .35, isi: .12, renk: '255,226,180' }); HIPO.tepe(R, t, { tribun: 'dolu' });
  R.kat(4, .62, .7); for (const K of KUMELER2) R.koyu({ l: K.paths }, { pay: 2, payA: .4 });
}, { kam: [['lt:0', { x: 900, y: 540, z: .96 }], ['lt:5.4', { x: 900, y: 570, z: 1.04 }]] });

// B: 3B mimari (three.js) + 2B kâğıt kalabalık; kamera güneyden, alçalarak ve yaklaşarak (yalnız t'ye bağlı)
const KUM3 = (() => { const r = rng(9), out = []; for (let i = 0; i < 11; i++) out.push({ x: -170 + i * 32 + (r() - .5) * 14, z: (i % 2 ? -1 : 1) * (28 + r() * 30), n: 5 + Math.floor(r() * 4), tohum: 90 + i }); return out; })();
const ORTA3 = { x: -10, z: 38, n: 7, tohum: 777 };
function kume3(R, k, o = {}) { const p = HIPO3B.izd(k.x, 0, k.z), K = HIPO.kume(p.x, p.y, k.n, Math.max(3, p.s * 2.4), k.tohum); return { K, p }; }
plan('B3B', 5.4, 'genis', (R, st) => { const t = st.t, lt = st.t - st.at, h = ey(st, 'hipodrom', .8), b = ey(st, 'binlerce', .6), o = ey(st, 'olecek', 1.1, E.lin);
  const u = E.sine(clamp(lt / 10)), pos = { x: lerp(-50, -25, u), y: lerp(290, 200, u), z: lerp(300, 205, u) }, hedef = { x: lerp(-25, -12, u), y: 0, z: lerp(4, 20, u) };
  R.havuz(820, 500, 1200, { kar: .3, isi: .1, renk: '255,226,180' });
  R.kat(0, 1, 0); HIPO3B.bas(R, t, pos, hedef);
  R.kat(2, 1, .5); HIPO3B.kalabalik(R, t, { v: lerp(.3, .2, b) });
  R.kat(4, 1, .7); for (const k of KUM3) { const { K } = kume3(R, k); R.koyu({ l: K.paths }, { pay: 2, payA: .4 }); }
  { const { K } = kume3(R, ORTA3); if (o <= 0) { R.kat(4, 1, .7); R.koyu({ l: K.paths }, { pay: 2, payA: .4 }); } else KAGIT.kaldir(R, K.paths, K.taban, o, { solar: true, cik: 380, izKat: 1, izP: 1, ustKat: 6, vIz: .92, izA: 1, izBlur: 1, pay: 2, izYol: K.iz }); }
  R.kat(5, 1, 0); HIPO.dumanPerde(R, t, 380, 820, 1 - h * .85); HIPO.dumanPerde(R, t * 1.3 + 4, 300, 560, .5, 17);
}, { eylem: [{ at: 5.4 + 1.5, ad: 'hipodrom', roi: [200, 300, 1500, 500] }, { at: 5.4 + 2.8, ad: 'binlerce', roi: [100, 100, 1700, 300] }, { at: 5.4 + 4.0, ad: 'olecek', roi: [800, 500, 300, 300] }], kam: SABIT });
