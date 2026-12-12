// Theodora ön sınama: karar noktaları 3 (Hipodrom setleri), 19 (sayfa dili), 20 (kaldırma, iz, boşluk). SESSİZ, kredisiz.
// Her plan çekim listesindeki bir planın sınama karesidir; eylemler plan başından saniyeyle (cekim.md Kamera sütunundaki çapa zamanları).
'use strict';
const fT = t => (RESSAM && RESSAM.pozT ? RESSAM.pozT(t) : t);
let _T = 0; const sira = [];
// pp(id, süre, ölçek, çiz, {eylem adı: [plan içi sn, roiW]}, kam, tr)
function pp(id, dur, olcek, ciz, ey = {}, kam, tr) { const at = _T; _T += dur; sira.push(id);
  plan(id, at, olcek, ciz, { eylem: Object.entries(ey).map(([ad, [s, roiW]]) => ({ at: at + s, ad, roiW })), kam: kam && kam.map(([s, v, e]) => ['lt:' + s, v, e]), tr }); }
const ey = (st, ad, d = .5, e) => EY({ ...st, t: fT(st.t) }, ad, d, e);
const KIZ = { cins: 'k', yas: 0, donem: 'cocuk' };

// ── Sınama 3: Hipodrom ──
// kum kümeleri (TEPE): sabit tohumlar, P007a ve P104 aynı geometriyi kullanır
const KUMELER = (() => { const r = rng(5), out = []; for (let i = 0; i < 16; i++) { const x = 420 + (i % 8) * 140 + (r() - .5) * 60, y = 470 + Math.floor(i / 8) * 190 + (r() - .5) * 30; out.push({ ...HIPO.kume(x, y, 5 + Math.floor(r() * 4), 7, 50 + i), x }); } return out; })();
const ORTA = HIPO.kume(560, 690, 7, 7.5, 777);   // P007a'da kaldırılan tek küme (spinanın önünde)

pp('P007a', 5.4, 'genis', (R, st) => { const t = st.t, h = ey(st, 'hipodrom', .8), b = ey(st, 'binlerce', .6), o = ey(st, 'olecek', 1.1, E.lin);
  R.havuz(760, 420, 1100, { kar: .35, isi: .12, renk: '255,226,180' }); R.kenarIsik({ katlar: [2, 3, 6], d: 3, r: 1400, a: .6, x: 300, y: -300 });
  HIPO.tepe(R, t, { tribun: 'dolu', ekSira: b });
  R.kat(4, .62, .7); for (const K of KUMELER.slice(0, 5)) R.koyu({ l: K.paths }, { pay: 2, payA: .4 });
  KAGIT.kaldir(R, ORTA.paths, ORTA.taban, o, { solar: true, cik: 380, izKat: 1, izP: .55, ustKat: 6, vIz: .88, izA: .9, izBlur: 2, pay: 2, izYol: ORTA.iz });
  if (o <= 0) { R.kat(4, .62, .7); R.koyu({ l: ORTA.paths }, { pay: 2, payA: .4 }); }
  R.kat(5, .7, 0); HIPO.dumanPerde(R, t, 380, 820, 1 - h * .85);
}, { hipodrom: [1.5, [300, 380, 1300, 460]], binlerce: [2.8, [400, 260, 1200, 120]], olecek: [4.0, [480, 560, 160, 160]] },
  [[0, { x: 900, y: 520, z: .9 }], [1.1, { x: 900, y: 540, z: .96 }], [3.7, { x: 905, y: 560, z: 1.02 }], [5.4, { x: 905, y: 570, z: 1.04 }]]);

pp('P007b', 3.0, 'ayrinti', (R, st) => { const t = st.t, d = ey(st, 'olenlere', .8);
  R.havuz(905, 600, 700, { kar: .3, isi: .1, renk: '255,226,180' });
  HIPO.tepe(R, t, { tribun: 'dolu', p1: true });
  KAGIT.kaldir(R, ORTA.paths, ORTA.taban, 1, { izKat: 1, izP: 1, vIz: .88, izA: .9, izBlur: 2, izYol: ORTA.iz });
  R.kat(5, 1, 0); HIPO.dumanPerde(R, t * .4, 630, 720, 1 - d, 9);
}, { olenlere: [1.5, [500, 620, 120, 100]] }, [[0, { x: 560, y: 668, z: 3.6 }], [3, { x: 560, y: 668, z: 3.9 }]]);

pp('P104', 6.1, 'genis', (R, st) => { const t = st.t, w = ['gore', 'gun', 'binden'].map(a => ey(st, a, .65, E.lin));
  R.havuz(760, 420, 1100, { kar: .38, isi: .1, renk: '255,226,180' }); R.kenarIsik({ katlar: [2, 3, 6], d: 3, r: 1400, a: .6, x: 300, y: -300 });
  HIPO.tepe(R, t, { tribun: 'dolu' });
  KUMELER.forEach(K => { const dalga = K.x < 700 ? 0 : K.x < 1000 ? 1 : 2, u = w[dalga];
    if (u <= 0) { R.kat(4, .62, .7); R.koyu({ l: K.paths }, { pay: 2, payA: .4 }); } else KAGIT.kaldir(R, K.paths, K.taban, u, { solar: true, cik: 380, izKat: 1, izP: .55, ustKat: 6, vIz: .88, izA: .9, izBlur: 2, pay: 2, izYol: K.iz }); });
}, { gore: [.8, [350, 380, 330, 400]], gun: [2.1, [700, 380, 300, 400]], binden: [3.4, [1000, 380, 330, 400]] },
  [[0, { x: 900, y: 540, z: .96 }], [6.1, { x: 900, y: 560, z: 1.02 }]]);

// P009: sayfa çevrilir; tepe, tribün dolu ama soluk; kum boş; üç küçük oturan figür ve gölgeleri
const UC = [[850, 712], [905, 718], [960, 712]];
function ucKizTepe(R, t, g, s = 64) { // gölge: alçak güneş (sol üst), g: gölge uzama 0..1
  R.kat(4, .62, .4); const gr = R.g(); gr.save(); gr.fillStyle = 'rgba(40,26,14,.42)'; for (const [x, y] of UC) { const L = s * (.4 + 1.3 * g); gr.beginPath(); gr.ellipse(x + L * .55, y + 4, L * .62, s * .1, .12, 0, TAU); gr.fill(); } gr.restore();
  for (const [x, y] of UC) R.kisi({ ...KIZ, x, y, boy: s * 1.4, f: x < 900 ? 1 : -1, poz: 'otur', golge: false }); }
pp('P009', 3.0, 'genis', (R, st) => { const t = st.t, g = ey(st, 'yil', .8);
  R.havuz(905, 600, 900, { kar: .3, isi: .12, renk: '255,230,190' }); R.kenarIsik({ katlar: [4], d: 2, r: 900, a: .7, x: 500, y: 300 });
  HIPO.tepe(R, t, { tribun: 'soluk' }); ucKizTepe(R, t, g);
}, { yil: [.8, [860, 680, 240, 60]], once: [2.1, [820, 640, 200, 120]] },
  [[0, { x: 900, y: 560, z: .95 }], [1.8, { x: 905, y: 640, z: 1.1 }], [2.1, { x: 905, y: 670, z: 1.25 }, E.out3], [3, { x: 905, y: 680, z: 1.4 }]], { type: 'zaman', dur: .45 });

// P010: kum düzeyi, üç kız oturan, çelenk kuşakları; dolu ama soluk uzak tribün
function celenk(R, k, a) { const [bx, by] = k.bas, r = k.boy * .066 * .6, q = []; for (let i = 0; i < 7; i++) { const u = i / 6, x = bx + (u - .5) * r * 1.9, y = by - r * .62 + Math.abs(u - .5) * r * .55; q.push(YOL.ell(x, y, r * .22, r * .12, (u - .5) * 1.2)); }
  R.ton({ l: q }, lerp(.3, .66, a), 1, { kenar: false }); }
pp('P010', 4.8, 'orta', (R, st) => { const t = st.t, u = ey(st, 'uc', .6), k2 = ey(st, 'kiz', .5);
  R.havuz(700, 520, 1100, { kar: lerp(.62, .35, u), isi: lerp(.05, .2, u), renk: '255,214,160' }); R.kenarIsik({ katlar: [2], d: 5, r: 1500, a: lerp(.1, .95, u), x: -200, y: 560 });
  HIPO.kumDuzey(R, t, { tribun: 'soluk', zy: 600 });
  R.kat(2, 1, .8); const ks = [[700, 900, 1], [960, 905, -1], [1220, 898, -1]].map(([x, y, f], i) => { const k = R.kisi({ ...KIZ, x, y, boy: 560, f, poz: 'otur', basEgim: i === 1 ? -.05 : .04, golge: false }); return k; });
  R.kat(3, 1, 0); for (const k of ks) celenk(R, k, k2);
  R.kat(5, 1.1, 0); HIPO.kumTozu(R, t, 760, 980, .5);
}, { uc: [2.1, [640, 560, 640, 360]], kiz: [3.4, [700, 520, 560, 120]] }, [[0, { x: 960, y: 640, z: 1 }], [4.8, { x: 960, y: 650, z: 1.06 }]]);

// P014: loca arkasından yüksek açı; dolu taş parapet; iki tribün; iki araba (≤ 2 döngü/sn)
pp('P014', 3.2, 'genis', (R, st) => { const t = st.t, s = ey(st, 'sehirde', .7), h = ey(st, 'herkes', .7);
  R.havuz(900, 420, 1100, { kar: .35, isi: .12, renk: '255,226,180' });
  R.kat(0, .3, 0); R.ton(YOL.rect(-800, -600, 3600, 900), .52, 1, { kenar: false });
  { const r = rng(4); const yol = YOL.P(q => { q.moveTo(-800, 300); let x = -800; while (x < 2800) { const w = 90 + r() * 200, hh = 20 + r() * 70; q.lineTo(x, 300 - hh); if (r() < .5) { q.lineTo(x + w * .5, 300 - hh - w * .14); } q.lineTo(x + w, 300 - hh); q.lineTo(x + w, 300 - hh * .4); x += w + r() * 30; q.lineTo(x, 300 - hh * .4); } q.lineTo(2800, 340); q.lineTo(-800, 340); q.closePath(); });
    R.koyu(yol, { pay: 3, payA: .25 }); R.sis(1 - s * .6, '200,186,160'); }
  HIPO.tepe(R, t, { tribun: 'dolu', ekSira: h, g: { cy: 620, b: 150 }, ust: true });
  R.kat(4, .65, .6); const sp = (f, ph) => { const an = (t * .5 + ph) * TAU / 2.4; return [900 + Math.cos(an) * 520, 620 + Math.sin(an) * 110, Math.sin(an) > 0 ? -1 : 1]; };
  for (const [ph, d] of [[0, 'cizgili'], [.45, 'duz']]) { const [x, y, f] = sp(1, ph); HIPO.araba(R, x, y, 58, f, t * 1.8, d); }
  R.kat(7, 1.2, .9); HIPO.parapet(R, 880, .2);
}, { sehirde: [.8, [0, 150, 1920, 180]], herkes: [1.5, [200, 380, 1500, 200]] }, [[0, { x: 900, y: 560, z: 1 }], [3.2, { x: 960, y: 560, z: 1.03 }]]);

// P015: tribün dibi; sol küme Yeşiller (çizgili açık), sağ küme Maviler (düz koyu); etiketler; kafesin üstünde çizgili flama
pp('P015', 7.4, 'orta', (R, st) => { const t = st.t, tu = ey(st, 'tutar', .6), y1 = ey(st, 'yesiller', .5), m1 = ey(st, 'maviler', .5), y2 = ey(st, 'yesillerin', .6);
  R.havuz(960, 360, 1200, { kar: .4, isi: .14, renk: '255,226,180' }); R.kenarIsik({ katlar: [2, 3], d: 4, r: 1300, a: .6, x: 960, y: -200 });
  R.kat(0, .3, 0); R.ton(YOL.rect(-800, -600, 3600, 2400), .46, 1, { kenar: false }); for (let k = 0; k < 8; k++) R.ton(YOL.rect(-800, 120 + k * 70, 3600, 8), .38, 1, { kenar: false });
  R.kat(1, .6, .3); R.ton(YOL.rect(-800, 830, 3600, 600), .7, 1, { kenar: false });
  const dal = tu > 0 ? .6 * Math.max(0, 1 - (st.t - E_(st, 'tutar')) / 2.5) : 0;
  R.kat(2, .9, .6); for (let k = 0; k < 3; k++) { KALABALIK.serit(R, { y: 520 + k * 130, x0: -200, x1: 820, s: 16 + k * 4, tohum: 10 + k, t, dalga: dal, sopa: .25 }); KALABALIK.serit(R, { y: 520 + k * 130, x0: 1100, x1: 2120, s: 16 + k * 4, tohum: 20 + k, t, dalga: dal, sopa: .25 }); }
  R.kat(3, 1, .7); const r = rng(3);
  for (let i = 0; i < 6; i++) { const x = 60 + i * 130 + r() * 30; HIPO.flama(R, x, 560 + (i % 2) * 60, 260 * (.55 + .45 * y1), -.3 - r() * .2, 'cizgili', t, y1, { yon: -1 }); }
  for (let i = 0; i < 6; i++) { const x = 1150 + i * 130 + r() * 30; HIPO.flama(R, x, 560 + (i % 2) * 60, 260 * (.55 + .45 * m1), .3 + r() * .2, 'duz', t, m1); }
  R.kat(4, 1.1, .8); HIPO.kafes(R, 240, 1000, 380, 210); HIPO.ayi(R, 380 + Math.sin(t * .8) * 80, 990, 130, Math.cos(t * .8) > 0 ? 1 : -1, t * .6); HIPO.flama(R, 440, 780, 170, -.3, 'cizgili', t, y2, { yon: -1 });
}, { tutar: [1.5, [100, 400, 1700, 300]], yesiller: [2.5, [0, 300, 860, 400]], maviler: [4.4, [1100, 300, 820, 400]], yesillerin: [6.0, [240, 560, 400, 260]] },
  [[0, { x: 960, y: 560, z: 1 }], [7.4, { x: 960, y: 570, z: 1.06 }]], undefined);
SHOTS[SHOTS.length - 1].ust = (ctx, st) => { const a1 = clamp((st.t - E_(st, 'yesiller')) / .25) * clamp((E_(st, 'yesiller') + 3.5 - st.t) / .25), a2 = clamp((st.t - E_(st, 'maviler')) / .25) * clamp((E_(st, 'maviler') + 3 - st.t) / .25);
  etiket(ctx, 'Yeşiller', 380, 230, a1, { px: 64, align: 'center', golge: 'rgba(0,0,0,.6)' }); etiket(ctx, 'Maviler', 1500, 230, a2, { px: 64, align: 'center', golge: 'rgba(0,0,0,.6)' }); };

// ── Sınama 20 (yandan kaldırma): P012 ayı kafesinin önü, baba kaldırılır, iz kalır; ayı ize döner ──
pp('P012', 3.9, 'orta', (R, st) => { const t = st.t, o = ey(st, 'olmus', 1.1, E.lin), a = ey(st, 'ayi', .5);
  R.havuz(820, 500, 1100, { kar: .45, isi: .16, renk: '255,222,170' }); R.kenarIsik({ katlar: [2, 4], d: 5, r: 1300, a: .8, x: 200, y: 200 });
  HIPO.kumDuzey(R, t, { tribun: 'soluk', zy: 560 });
  R.kat(2, 1, .7); HIPO.kafes(R, 980, 930, 620, 420); const bx = 1260 + (a > 0 ? 0 : Math.sin(t * .9) * 160);
  HIPO.ayi(R, a > 0 ? 1180 : bx, 920, 200, a > .5 ? -1 : (Math.cos(t * .9) > 0 ? 1 : -1), a > 0 ? 0 : t * .7);
  R.koyu(YOL.rect(1000, 640, 14, 40), { pay: 2 }); R.koyu({ l: [YOL.ell(1007, 700, 18, 18), YOL.rect(1001, 712, 12, 60), YOL.rect(1001, 760, 26, 10)] }, { pay: 2 });   // kanca + anahtar (göğüs hizası)
  const baba = KISI.yap({ cins: 'e', yas: .5, donem: '532', x: 700, y: 950, boy: 620, f: 1 });
  const parts = [...baba.koyu.l];
  if (o <= 0) { R.kat(3, 1, .8); R.kisi({ cins: 'e', yas: .5, donem: '532', x: 700, y: 950, boy: 620, f: 1, golge: false }); }
  else KAGIT.kaldir(R, parts, [700, 950], o, { izKat: 1, izP: .7, ustKat: 6, vIz: .8, izA: .9, izBlur: 2, cik: 1300, izYol: [HIPO.tabanIz(700, 942, 150, 26)] });
}, { olmus: [.8, [480, 300, 440, 680]], ayi: [2.5, [1080, 700, 300, 240]] }, [[0, { x: 860, y: 600, z: 1.12 }], [.8, { x: 860, y: 600, z: 1.1 }], [3.9, { x: 900, y: 560, z: .96 }]]);

// ── Sınama 19: sayfa dili ──
// P019b: kum düzeyi → belge zemini; geri çekilme; kodeks kenarı; kalem ucu
pp('P019b', 4.8, 'genis', (R, st) => { const t = st.t, s = ey(st, 'sahneyi', .8), k = ey(st, 'tarihci', .5), p = ey(st, 'prokopios', 1.0, E.lin);
  R.havuz(960, 520, 1400, { kar: .4, isi: .14, renk: '255,222,170' }); R.kenarIsik({ katlar: [2], d: 4, r: 1500, a: .7, x: -100, y: 560 });
  HIPO.kumDuzey(R, t, { tribun: 'soluk', zy: 600, p1: true });
  R.kat(1, 1, 0); if (s > 0) { for (let i = 0; i < 4; i++) for (let j = 0; j < 5; j++) R.resim('yazi', YAZI_KIRP, YOL.rect(0, 0, 1920, 1080), [i * 540 - (j % 2) * 230, j * 250, 540, 250], { mod: 'multiply', a: .26 * s }); BSET.belge(R, 120, 40, 1700, 1000, { a: .3 * s, tohum: 8 }); }
  R.kat(2, 1, .8); [[700, 905, 'otur', 1], [960, 905, 'dur', -1], [1220, 900, 'otur', -1]].forEach(([x, y, poz, f]) => { const k = KISI.yap({ ...KIZ, x, y, boy: poz === 'dur' ? 700 : 560, f, poz, imza: poz === 'dur' ? 'atki' : null }); R.koyu(k.koyu); for (const q of k.vurgu.l) R.ton(q, .66, 1, { kw: 3 }); });
  R.kat(5, 1, .9); SAYFA.masa(R, 0, 0, 1920, 1080); SAYFA.kodeksKenar(R, 0, 0, 1080, t, { w: 260 });
  R.kat(6, 1, .9); SAYFA.satir(R, 1380, 120, 420, p, .16); if (p > 0) SAYFA.kalem(R, 1380 + 420 * p, 118, { L: 380, a: -.95 });
}, { sahneyi: [.8, [200, 200, 1500, 700]], tarihci: [2.8, [0, 0, 260, 1080]], prokopios: [4.0, [1360, 40, 460, 140]] },
  [[0, { x: 960, y: 560, z: 1.15 }], [.8, { x: 960, y: 560, z: 1.12 }], [2.8, { x: 860, y: 540, z: .86 }, E.out3], [4.8, { x: 860, y: 540, z: .82 }]]);

// P125: kodeks çerçevesi içinde gece saray koridoru; imparator yürür; gölge kâğıdı başın üstüne kayar (söylenti), sonra çekilir
pp('P125', 7.7, 'genis', (R, st) => { const t = st.t, k = ey(st, 'kalkip', 1.4, E.lin), b = ey(st, 'basi', .5), y = ey(st, 'kaybolmus', .5), g = ey(st, 'yerine', .5);
  const YED = !window.P125_ASIL, son = YED ? y * (1 - g) : 0;   // yedek (C5 #8): kandil söner, bütün figür karanlığa gömülür; `yerine`de yeniden yanar
  R.palet('gece'); R.havuz(1100, 430, 1100, { kar: lerp(.35, .95, son), isi: lerp(.25, 0, son), renk: '255,196,120', parla: { x: 1300, y: 430, r: 60, a: .6 * (1 - son) } }); R.kenarIsik({ katlar: [2], d: 4, r: 900, a: .8 * (1 - son), x: 1300, y: 430 });
  R.kat(0, .5, 0); R.ton(YOL.rect(-800, -600, 3600, 2400), .5, 1, { kenar: false }); for (let i = -2; i < 12; i++) R.ton(YOL.rect(i * 250 - 100, 180, 220, 640), .58, 1, { kenar: false }); R.ton(YOL.rect(-800, 840, 3600, 600), .4, 1, { kenar: false });
  R.ton(YOL.P(q => { q.moveTo(1250, 520); q.lineTo(1250, 400); q.arc(1300, 400, 50, Math.PI, 0); q.lineTo(1350, 520); q.closePath(); }), .1, 1, { kw: 3 });   // niş (yan duvarda; kemerin ortasında asılı kandil yok)
  if (son < .98) R.ates(YOL.sp([[1288, 500], [1300 + 18 * b, 500 - 44 * (1 - son)], [1312, 500]], true, 1), .9, { kutu: [1280, 450, 40, 52], a: 1 - son }); R.ton(YOL.ell(1300, 506, 22, 8), .5, 1, { kenar: false });
  BIZANS.taht(R, 380, 840, .8, 600, 1);
  R.kat(2, 1, .8); const x = lerp(470, 1150, k), J = { cins: 'e', yas: .62, donem: '532', sapka: 'tac532', x, y: 840, boy: 520, f: 1, poz: k > 0 && k < 1 ? 'yuru' : (k <= 0 ? 'otur' : 'dur'), faz: k * 2.2, go: Math.sin(k * Math.PI) };
  const jk = R.kisi({ ...J, golge: false });
  R.kat(3, 1, .9); const ku = YED ? 0 : y * (1 - g); if (ku > 0) { const [hx, hy] = jk.bas, w = 200; R.koyu(YOL.sp([[hx - w + (1 - ku) * 400, hy - 120], [hx + 120 + (1 - ku) * 400, hy - 140], [hx + 130 + (1 - ku) * 400, hy + 60], [hx - w + 30 + (1 - ku) * 400, hy + 80]], true, .5), { renk: 'rgb(14,12,14)', pay: 3, payA: .3 }); }
  R.kat(6, 1, .9); SAYFA.masa(R, 20, 20, 1880, 1040, .3); SAYFA.kodeksKenar(R, 20, 20, 1040, t, { w: 160 });
}, { kalkip: [1.5, [400, 300, 500, 560]], basi: [2.8, [1260, 430, 80, 90]], kaybolmus: [4.7, [960, 220, 400, 260]], yerine: [6.3, [960, 220, 400, 260]] },
  [[0, { x: 900, y: 540, z: 1 }], [7.7, { x: 1000, y: 540, z: 1.04 }]]);

// ── Sınama 20: P115 kubbe altında yakın figürler ve noktalı boşluklar; P107 harita önünde şerit, her onuncu figür kaldırılır ──
pp('P115', 6.1, 'yakin', (R, st) => { const t = st.t, i1 = ey(st, 'ihtimalle', .6), kd = ey(st, 'kadar', .7), hp = ey(st, 'hipodromda', .6), kb = ey(st, 'kaybetmisti', .7);
  R.palet('altin'); R.havuz(960, 300, 1300, { kar: .45, isi: .12, renk: '255,226,180' });
  R.kat(0, .4, 0); R.ton(YOL.rect(-800, -600, 3600, 2400), .5, 1, { kenar: false }); for (let i = 0; i < 9; i++) R.ton(YOL.P(q => { const x = i * 240 - 40; q.moveTo(x, 360); q.lineTo(x, 220); q.arc(x + 50, 220, 50, Math.PI, 0); q.lineTo(x + 100, 360); q.closePath(); }), .72, 1, { kw: 3 });
  const isikX = lerp(1700, 980, kd) + lerp(0, 900, kb); const g0 = R.g(); g0.save(); g0.globalAlpha = .28; g0.fillStyle = 'rgb(255,236,196)'; g0.beginPath(); g0.moveTo(isikX - 160, -100); g0.lineTo(isikX + 160, -100); g0.lineTo(isikX + 420, 1200); g0.lineTo(isikX + 60, 1200); g0.closePath(); g0.fill(); g0.restore();
  const F = [[520, 1, .62], [900, -1, .55], [1380, 1, .7]], B = [[700, -1], [1160, 1], [1640, -1]];
  R.kat(1, .9, 0); for (const [x, f] of B) { const k = KISI.yap({ cins: 'e', yas: .5, donem: '532', x, y: 2050, boy: 1900, f }); for (const p of k.koyu.l) KAGIT.bosluk(R, p, lerp(.46, .62, hp), i1); }
  R.kat(2, 1, .8); for (const [x, f, ya] of F) R.kisi({ cins: 'e', yas: ya, donem: '532', x, y: 2050, boy: 1900, f, golge: false });
}, { ihtimalle: [.8, [600, 300, 1200, 780]], kadar: [2.8, [900, 0, 700, 1080]], hipodromda: [4.0, [600, 300, 1200, 780]], kaybetmisti: [5.3, [900, 0, 900, 1080]] },
  [[0, { x: 960, y: 540, z: 1 }], [6.1, { x: 960, y: 560, z: 1.05 }]]);

const SERIT = figurSirasi([[-100, 900], [2020, 900]], 15, 44, { sik: 2.0, yj: .2 });
pp('P107', 5.2, 'genis', (R, st) => { const t = st.t, b = ey(st, 'bakiyorum', 1.0, E.io2), o = ey(st, 'onda', 1.0, E.lin);
  R.palet('krem'); R.havuz(960, 500, 1300, { kar: .3, isi: .1, renk: '255,230,190' });
  R.kat(0, .5, 0); R.ton(YOL.rect(-800, -600, 3600, 2400), .78, 1, { kenar: false }); R.resim('harita', null, YOL.rect(100, 60, 1720, 760), [100, 60, 1720, 760], { mod: 'multiply', a: .4, filtre: 'grayscale(1) contrast(.8)' });
  const xs = lerp(-100, 2020, b);
  SERIT.forEach((F, i) => { if (F.x > xs) return; if (i % 10 === 5 && o > 0) KAGIT.kaldir(R, [F.P], [F.x, F.y], o, { izKat: 1, izP: 1, ustKat: 6, vIz: .95, izA: .9, izBlur: 1, cik: 1200, pay: 2, izYol: [HIPO.tabanIz(F.x, F.y - 4, F.w * 1.1, 9, i)] }); else { R.kat(3, 1, .6); R.koyu(F.P, { pay: 2, payA: .4 }); } });
}, { bakiyorum: [1.5, [0, 780, 1920, 160]], onda: [3.7, [0, 700, 1920, 260]] }, [[0, { x: 960, y: 540, z: 1 }], [5.2, { x: 960, y: 560, z: 1.04 }]]);
