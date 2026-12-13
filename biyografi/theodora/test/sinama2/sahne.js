// Theodora ön sınama, ikinci sayfa: 26 (kapı, sürgü, fener, gemi, iskele), 27 (kubbe altı kalabalık), 16 (kefen durağı), 5 (oturan erkek ve kalkış),
// 7 (Theodora pozları), 1 (P073 sütun, P109 kırık duvar), 11 (örgü ve yırtık), 25 (yüzsüz erkek bel üstü ve yedeği). SESSİZ, kredisiz.
'use strict';
const fT = t => (RESSAM && RESSAM.pozT ? RESSAM.pozT(t) : t);
let _T = 0;
function pp(id, dur, olcek, ciz, ey = {}, kam, tr) { const at = _T; _T += dur;
  plan(id, at, olcek, ciz, { eylem: Object.entries(ey).map(([ad, [s, roiW]]) => ({ at: at + s, ad, roiW })), kam: kam && kam.map(([s, v, e]) => ['lt:' + s, v, e]), tr }); }
const ey = (st, ad, d = .5, e) => EY({ ...st, t: fT(st.t) }, ad, d, e);
const ODA = (R, t, o = {}) => { R.kat(0, .6, 0); BIZANS.oda(R, t, { zy: o.zy ?? 900, tohum: o.tohum ?? 9 }); };
// tek kanatlı kapı (orta dikiş yok): x, y (alt), w, h; acik 0 (kapalı) .. 1 (açık: kanat menteşeden döner, daralır); kasa koyu
function kapi(R, x, y, w, h, acik = 0, v = .44) { R.ton(YOL.rect(x - 24, y - h - 24, w + 48, h + 24), .24, 1, { kw: 3 }); R.ton(YOL.rect(x, y - h, w, h), .12, 1, { kenar: false });
  const ww = w * (1 - .8 * acik); R.ton(YOL.poly([[x, y - h], [x + ww, y - h + h * .04 * acik], [x + ww, y - h * .04 * acik], [x, y]]), v, 1, { kw: 3 }); return ww; }

// 26a P037: açık kâğıt zemin, tek kanatlı kapı kapanır; sol yarıda yamuk tablion kalıbı, sağ yarıda perde saçağı kalıbı, kilit kenarında kısa yatay sürgü
pp('P037', 5, 'orta', (R, st) => { const t = st.t, k = ey(st, 'kapatiyor', .6), r1 = ey(st, 'rutbe', .3), s1 = ey(st, 'sahne', .3), e1 = ey(st, 'evlenemez', .3);
  R.palet('krem'); R.havuz(960, 480, 1100, { kar: .3, isi: .12 });
  R.kat(0, .5, 0); R.ton(YOL.rect(-800, -600, 3600, 2400), .84, 1, { kenar: false }); R.kat(1, .8, .5);
  R.kisi({ cins: 'k', yas: .3, donem: '532', x: 420, y: 960, boy: 560, f: 1, golge: false }); R.kisi({ cins: 'e', yas: .6, donem: '532', x: 1500, y: 960, boy: 600, f: -1, golge: false });
  R.kat(2, 1, .8); const ww = kapi(R, 740, 980, 440, 760, 1 - k, .5);
  if (r1 > 0) R.ton(YOL.poly([[780, 560], [900, 570], [892, 690], [788, 676]]), .6, r1, { kw: 2 });
  if (s1 > 0) { const q = []; for (let i = 0; i < 6; i++) q.push(YOL.ell(990 + i * 30, 330, 16, 22)); R.ton(YOL.rect(975, 300, 190, 26), .3, s1, { kw: 2 }); for (const e of q) R.ton(e, .3, s1, { kenar: false }); }
  if (e1 > 0) R.ton(YOL.rect(1060 - 60 * (1 - e1), 600, 96, 18), .2, 1, { kw: 2 });
}, { kapatiyor: [.8, [740, 220, 440, 760]], rutbe: [2.0, [780, 560, 120, 130]], sahne: [3.0, [975, 300, 190, 60]], evlenemez: [4.0, [1000, 590, 160, 40]] }, [[0, { x: 960, y: 560, z: 1 }], [5, { x: 960, y: 560, z: 1.08 }]]);
// 26b P039: oda, sağda iki kısa sürgülü kapı, solda imparatoriçe; `yasa`da sürgüler döşemeye düşer, paralel ve yatık kalır
pp('P039', 5, 'genis', (R, st) => { const t = st.t, d = ey(st, 'yasa', .6, E.in2);
  R.havuz(960, 500, 1200, { kar: .45, isi: .14 }); ODA(R, t);
  R.kat(2, .9, .7); kapi(R, 1260, 900, 300, 560, 0, .46);
  for (const [x, y, w, dx] of [[1330, 560, 90, -30], [1420, 700, 80, 20]]) { const yy = lerp(y, 905 + dx * .2, d), a = d * (dx > 0 ? .06 : .03); R.ton(YOL.poly([[x, yy], [x + w, yy + a * w], [x + w, yy + 16 + a * w], [x, yy + 16]]), .2, 1, { kw: 2 }); }
  R.kisi({ cins: 'k', yas: .75, donem: '532', sapka: 'tac532', x: 520, y: 900, boy: 560, f: 1, golge: false });
}, { yasa: [2.0, [1300, 540, 260, 400]] }, [[0, { x: 960, y: 560, z: 1 }], [5, { x: 960, y: 560, z: 1.04 }]]);
// 26c P150: gece liman; pruva feneri direğe sabit, gövdeye oturur (sarkmaz); direk + eğik seren; arkada üç gemi
pp('P150', 5, 'yakin', (R, st) => { const t = st.t, f = ey(st, 'gemiye', .4);
  R.palet('gece'); R.havuz(1100, 600, 1000, { kar: .5, isi: .2 * f, renk: '255,200,120', parla: { x: 1230, y: 770, r: 70, a: .7 * f } });
  R.kat(0, .2, 0); R.tonGrad(YOL.rect(-800, -600, 3600, 1400), .16, .34, -100, 760);
  R.kat(1, .4, 0); for (const [gx, gs] of [[300, 60], [560, 70], [760, 55]]) GEMI.ciz(R, gx, 760, gs, t, { pay: 2 }); R.sis(.35, '40,44,56');
  R.kat(2, .6, 0); R.tonGrad(YOL.rect(-800, 760, 3600, 800), .3, .16, 760, 1100);
  R.kat(4, 1, .8); GEMI.ciz(R, 1050, 1000, 260, t, { f: 1, iskele: 1, iskeleX: -60, iskeleL: 190 });
  R.koyu({ l: [YOL.rect(1212, 760, 36, 50), YOL.poly([[1206, 760], [1230, 740], [1254, 760]])] }, { pay: 3 }); if (f > 0) R.ates(YOL.ell(1230, 786, 12 * f, 18 * f), 1, { a: f });   // fener: gövdeye oturur
}, { gemiye: [2.0, [1180, 720, 100, 110]] }, [[0, { x: 1100, y: 600, z: 1.1 }], [5, { x: 1000, y: 560, z: .96 }]]);
// 26d P112: 537 silueti (basık kubbe, haçsız, alemsiz, dış payandasız) + iskele eğik çubuklu (dik ve yatay kesişmez); `açılan`da kubbe eteğindeki pencereler açığa çıkar
pp('P112', 5, 'genis', (R, st) => { const t = st.t, o = ey(st, 'otuz', .6), a = ey(st, 'acilan', .5);
  R.havuz(960, 360, 1300, { kar: .3, isi: .14 });
  R.kat(0, .2, 0); R.tonGrad(YOL.rect(-800, -600, 3600, 1600), .66, .8, -100, 800);
  R.kat(1, .6, .5); const cx = 960, zy = 860; R.ton(YOL.P(q => { q.rect(cx - 520, zy - 300, 1040, 300); q.rect(cx - 260, zy - 380, 520, 90); q.moveTo(cx - 300, zy - 380); q.ellipse(cx, zy - 380, 300, 150, 0, Math.PI, 0); q.closePath(); }), .4, 1, { kw: 4 });
  for (let i = 0; i < 14; i++) { const an = Math.PI + (i + .5) / 14 * Math.PI, x = cx + Math.cos(an) * 285, y = zy - 380 + Math.sin(an) * 38; R.ton(YOL.ell(x, y - 8, 9, 14), lerp(.3, .92, a), 1, { kenar: false }); }
  for (let i = 0; i < 8; i++) R.ton(YOL.rect(cx - 480 + i * 125, zy - 240, 40, 80), .3, 1, { kenar: false });
  R.kat(2, .8, .6); const kx = -o * 900; for (let i = 0; i < 6; i++) { const x = 560 + i * 140 + kx; R.ton(YOL.poly([[x, zy], [x + 18, zy], [x + 128, zy - 300], [x + 110, zy - 300]]), .26, 1, { kw: 2 }); R.ton(YOL.poly([[x + 20, zy - 150], [x + 34, zy - 150], [x - 40, zy - 260], [x - 54, zy - 260]]), .26, 1, { kw: 2 }); }
}, { otuz: [1.5, [400, 560, 1100, 300]], acilan: [3.0, [660, 420, 600, 60]] }, [[0, { x: 960, y: 560, z: 1 }], [5, { x: 960, y: 560, z: 1.04 }]]);
// 27 P114: kubbe altı (iç), yan pencerelerden yatay ışık şeritleri, dağınık kümeler (başlar farklı yönlere; sıra, saf, eğilme yok)
pp('P114', 5, 'genis', (R, st) => { const t = st.t, g = ey(st, 'gunu', 1.0, E.io2), d = ey(st, 'duranlarin', .6);
  R.palet('altin'); R.havuz(960, 420, 1200, { kar: .4, isi: .14, renk: '255,230,190' });
  R.kat(0, .4, 0); R.ton(YOL.rect(-800, -600, 3600, 2400), .5, 1, { kenar: false }); R.ton(YOL.P(q => { q.moveTo(160, 520); q.ellipse(960, 520, 800, 420, 0, Math.PI, 0); q.closePath(); }), .58, 1, { kw: 3 });
  for (let i = 0; i < 16; i++) { const an = Math.PI + (i + .5) / 16 * Math.PI, x = 960 + Math.cos(an) * 760, y = 520 + Math.sin(an) * 30 - 10; R.ton(YOL.ell(x, y, 12, 18), .9, 1, { kenar: false }); }
  for (let i = 0; i < 5; i++) R.ton(YOL.P(q => { const x = 120 + i * 400; q.moveTo(x, 700); q.lineTo(x, 600); q.arc(x + 40, 600, 40, Math.PI, 0); q.lineTo(x + 80, 700); q.closePath(); }), .86, 1, { kw: 2 });
  R.ton(YOL.rect(-800, 860, 3600, 600), .44, 1, { kenar: false });
  const gg = R.g(); gg.save(); gg.globalAlpha = .22 + .2 * d; gg.fillStyle = 'rgb(255,240,206)'; gg.beginPath(); gg.moveTo(1640, 640); gg.lineTo(1720, 640); gg.lineTo(900 - 300 * d, 1000); gg.lineTo(700 - 300 * d, 1000); gg.closePath(); gg.fill(); gg.restore();
  R.kat(2, 1, .7); for (const [x0, x1, y, tt] of [[200, 520, 960, 3], [700, 980, 990, 5], [1200, 1560, 950, 8]]) KALABALIK.serit(R, { y, x0: x0 + g * 80, x1: x1 + g * 80, s: 22, tohum: tt, t, dagink: true });
}, { gunu: [1.2, [200, 800, 1400, 260]], duranlarin: [3.2, [700, 640, 1000, 360]] }, [[0, { x: 960, y: 560, z: 1 }], [5, { x: 960, y: 560, z: 1.04 }]]);
// 16a P086: doruk; Theodora diz üstü orta, 3/4; `kefendir`de ters durak: vela ve manto kenarı durur, oda bir kademe kararır, yalnız omuz hattı ve manto kenarının çapraz yayı aydınlık
pp('P086', 5, 'orta', (R, st) => { const t = st.t, k = ey(st, 'kefendir', .35), tt = k > 0 ? E_(st, 'kefendir') : t;
  R.havuz(lerp(900, 1040, k), 420, lerp(900, 380, k), { kar: lerp(.45, .82, k), isi: .18, renk: '255,222,170', kat: 2 }); R.kenarIsik({ katlar: [3], d: 6, r: lerp(1100, 520, k), a: 1, x: 700, y: 260 });
  R.kat(0, .5, 0); BIZANS.oda(R, tt, { zy: 1300, tohum: 4 }); R.kat(1, .7, .3); BIZANS.perde(R, 1500, 2000, 0, 1300, tt, { bag: 1560, v: .66 });
  R.kat(3, 1, .9); theo(R, { x: 1000, y: 1500, boy: 1180, f: -1, basEgim: -.04, ruzgar: .2 * Math.sin(tt * .9) }, 1, true);
}, { kefendir: [2.5, [700, 200, 700, 700]] }, [[0, { x: 960, y: 560, z: 1 }], [2.5, { x: 975, y: 560, z: 1.03 }], [5, { x: 976, y: 560, z: 1.031 }]]);
// 16b P142: sur taşı, tiranın düz yüzlü kalkanı ve pelerin kenarı; `kefendir`de rüzgâr kesilir, pelerin ağır dikey kıvrımla iner
pp('P142', 5, 'yakin', (R, st) => { const t = st.t, k = ey(st, 'kefendir', .8, E.io2), tt = k > 0 ? E_(st, 'kefendir') : t;
  R.havuz(800, 400, 1100, { kar: .5, isi: .16 }); R.kat(0, .3, 0); R.tonGrad(YOL.rect(-800, -600, 3600, 1600), .5, .7, -100, 700);
  R.kat(1, .8, .5); for (let j = 0; j < 4; j++) for (let i = -1; i < 9; i++) R.ton(YOL.rect(i * 260 + (j % 2) * 130, 640 + j * 120, 250, 112), .42 + (i * 7 + j) % 3 * .03, 1, { kw: 3 });
  R.kat(2, 1, .8); R.koyu(YOL.ell(760, 520, 230, 230), { pay: 5 }); R.ton(YOL.ell(760, 520, 200, 200), .26, 1, { kenar: false });
  const sw = (1 - k) * Math.sin(tt * 3) * 60, dus = k; R.koyu(YOL.sp([[1100, -100], [1300, -100], [1360 + sw * .5 + dus * 20, 300], [1420 + sw - dus * 60, 640 + dus * 200], [1380 + sw * .6 - dus * 40, 900 + dus * 160], [1150, 1100], [1100, 1100]], true, .8), { pay: 5 });
  for (let i = 0; i < 3; i++) R.ic(YOL.sp([[1170 + i * 60, 0], [1220 + i * 50 + sw * .4, 400], [1240 + i * 40 + sw * .3 - dus * 20, 900 + dus * 100]], false, .8), 3);
}, { kefendir: [2.5, [1100, 300, 400, 700]] }, [[0, { x: 960, y: 560, z: 1 }], [5, { x: 960, y: 560, z: 1.04 }]]);
// 5 P087: oda geniş; Jüstinyen tahttan kalkar (`cesaret`), 0,5 sn'de tek hareket
pp('P087', 5, 'genis', (R, st) => { const t = st.t, c = ey(st, 'cesaret', .5, E.io2);
  R.havuz(900, 460, 1200, { kar: .45, isi: .16 }); R.kenarIsik({ katlar: [3], d: 4, r: 1200, a: .7, x: 1400, y: 300 }); ODA(R, t);
  R.kat(2, .85, .6); const JS = 600, oy = 900 - .3 * JS * KISI.yt('boyK', JUST.yas) + 10; BIZANS.taht(R, 700, 930, 1, oy, 1);
  R.kat(3, 1, .8); just(R, { x: 700 + c * 40, y: c < .5 ? 900 : 930, boy: JS, f: 1, poz: c < .5 ? 'otur' : 'dur', egim: c < .5 ? c * .3 : (1 - c) * .2 });
  for (const [x, i] of [[1180, 0], [1420, 1]]) R.kisi({ ...DAN, yas: .6 + i * .15, x, y: 930, boy: 600 - i * 20, f: -1, golge: false });
}, { cesaret: [2.0, [560, 300, 400, 640]] }, [[0, { x: 960, y: 560, z: 1 }], [5, { x: 960, y: 560, z: 1.04 }]]);
// 7 P083a/P081: Theodora konseyde ayakta, danışmanlar ona döner; P083a'da sabit duruş (orta, küçük ölçek)
pp('P081', 5, 'genis', (R, st) => { const t = st.t, d = ey(st, 'don', .3), a = ey(st, 'adim', .8, E.out2);
  R.havuz(1300, 480, 640, { kar: .55, isi: .18, kat: 2, parla: { x: 1300, y: 470, r: 110, a: .4 } }); R.kenarIsik({ katlar: [3], d: 4, r: 900, a: .8, x: 1300, y: 260 }); ODA(R, t);
  R.kat(2, .85, .6); const JS = 560, oy = 900 - .3 * JS * KISI.yt('boyK', JUST.yas) + 10; BIZANS.taht(R, 460, 930, 1, oy, 1);
  R.kat(3, 1, .8); just(R, { x: 460, y: 900, boy: JS, f: 1, poz: 'otur', basEgim: .04 });
  for (const [x, i] of [[760, 0], [990, 1]]) R.kisi({ ...DAN, yas: .6 + i * .15, x, y: 930, boy: 600 - i * 20, f: d > .5 ? 1 : -1, basEgim: .05, golge: false });
  theo(R, { x: lerp(1420, 1340, a), y: 930, boy: 640, f: -1, poz: a > 0 && a < 1 ? 'yuru' : 'dur', faz: a * .5, go: Math.sin(a * Math.PI) }, 1, true);
}, { adim: [1.0, [1200, 260, 300, 680]], don: [2.6, [640, 300, 460, 640]] }, [[0, { x: 960, y: 560, z: 1 }], [5, { x: 960, y: 560, z: 1.04 }]]);
// 1 P073: Konstantin Forumu; sütun (kalın porfir gövde, kaide, başı yalın heykel), kaidenin dibinde kalabalık; P109: kırık duvar parçası (alçak, eni boyundan geniş, tepesi eğik)
pp('P073', 5, 'genis', (R, st) => { const t = st.t;
  R.havuz(900, 400, 1300, { kar: .35, isi: .14 }); R.kat(0, .2, 0); R.tonGrad(YOL.rect(-800, -600, 3600, 1600), .5, .72, -100, 800);
  R.kat(1, .6, .5); BIZ.sehir(R, t, { zy: 860, sutunX: 980, sutunH: 520 });
  R.kat(3, 1, .7); KALABALIK.serit(R, { y: 1000, x0: -200, x1: 2100, s: 24, tohum: 33, t, yj: .5 });
}, {}, [[0, { x: 960, y: 520, z: .92 }], [5, { x: 960, y: 520, z: .95 }]]);
pp('P109', 5, 'genis', (R, st) => { const t = st.t, o = ey(st, 'otuz', 1.2, E.lin);
  R.havuz(960, 360, 1300, { kar: .3, isi: .12 }); R.kat(0, .2, 0); R.tonGrad(YOL.rect(-800, -600, 3600, 1600), .62, .78, -100, 800);
  R.kat(1, .6, .4); R.ton(YOL.rect(-800, 760, 3600, 700), .56, 1, { kenar: false }); for (let i = 0; i < 9; i++) R.ton(YOL.poly([[i * 230 - 100, 820 + (i % 3) * 30], [i * 230 + 60, 790 + (i % 2) * 40], [i * 230 + 140, 840], [i * 230 - 40, 870]]), .36, 1, { kw: 2 });
  for (let i = 0; i < 3; i++) R.cizgi(YOL.poly([[500 + i * 200, 860 - i * 8], [660 + i * 200, 830 - i * 8]], false), 9, .1, 1);
  const an = -1.2 + o * 1.4, gx = 960 + Math.cos(an) * 420, gy = 800 + Math.sin(an) * 60; R.ton(YOL.poly([[820, 800], [1100, 800], [gx + 120, gy + 30], [gx - 140, gy + 30]]), .4, .5, { kenar: false });
  R.kat(2, .8, .7); R.koyu(YOL.poly([[820, 805], [820, 640], [880, 600], [930, 630], [990, 580], [1060, 650], [1100, 690], [1100, 805]]), { pay: 4 });
}, { otuz: [2.0, [700, 700, 700, 200]] }, [[0, { x: 960, y: 560, z: 1 }], [5, { x: 960, y: 560, z: 1.04 }]]);
// 11 P055/P090: iki desen tek örgüye döner (`tek`), örgü yırtılıp ayrılır (`çatlıyor`)
pp('P055', 5, 'genis', (R, st) => { const t = st.t, tk = ey(st, 'tek', .6), cy = ey(st, 'catliyor', .6);
  R.havuz(960, 420, 1200, { kar: .35, isi: .14 }); R.kat(0, .3, 0); R.ton(YOL.rect(-800, -600, 3600, 2400), .46, 1, { kenar: false });
  R.kat(1, .7, .4); const x0 = 560, y0 = 220, W2 = 800, H2 = 420, ay = cy * 60;
  const g = R.g(); R.ton(YOL.rect(x0, y0, W2, H2), .7, 1, { kw: 4 });
  for (let k = 0; k < 8; k++) { const yy = y0 + k * H2 / 8, cizgili = k % 2 === 0, gx = (cizgili ? -1 : 1) * (1 - tk) * 260 + (cizgili ? -ay : ay); R.klipYol(YOL.rect(x0, y0, W2, H2));
    if (cizgili) { R.ton(YOL.rect(x0 + gx, yy, W2, H2 / 8), .86, 1, { kenar: false }); R.ton(YOL.rect(x0 + gx, yy + H2 / 16 - 6, W2, 12), .34, 1, { kenar: false }); }
    else R.ton(YOL.rect(x0 + gx, yy, W2, H2 / 8), .16, 1, { kenar: false }); R.klipBitir(); }
  if (cy > 0) R.ton(YOL.poly([[x0 + W2 / 2 - 8, y0], [x0 + W2 / 2 + 14, y0 + H2 * .3], [x0 + W2 / 2 - 10, y0 + H2 * .6 * cy], [x0 + W2 / 2 + 4, y0 + H2 * cy]], false), .46, 1, { kenar: false });
  R.kat(2, 1, .7); for (let k = 0; k < 2; k++) KALABALIK.serit(R, { y: 900 + k * 120, x0: -200, x1: 2100, s: 22 + k * 6, tohum: 70 + k, t });
}, { tek: [1.0, [560, 220, 800, 420]], catliyor: [3.0, [900, 220, 120, 420]] }, [[0, { x: 960, y: 560, z: 1 }], [5, { x: 960, y: 560, z: 1.04 }]]);
// 25 P103: kalabalıktan tek figüre iniş (yakın); asıl (bel üstü, baş görünür) ve yedek (omuz altından kırpılmış) yan yana iki plan
function p103(R, st, kirp) { const t = st.t, i2 = ey(st, 'iki', .4), s = ey(st, 'sikisiyor', .6);
  R.havuz(960, 400, 1200, { kar: .45, isi: .14 }); R.kat(0, .3, 0); R.ton(YOL.rect(-800, -600, 3600, 2400), .6, 1, { kenar: false });
  R.kat(1, .7, .4); for (let k = 0; k < 3; k++) KALABALIK.serit(R, { y: 700 + k * 90, x0: -200 + s * 60 * k, x1: 2100 - s * 60 * k, s: 30 + k * 8, tohum: 80 + k, t, dalga: .3 });
  R.kat(2, 1, .8); const k = KISI.yap({ cins: 'e', yas: .45, donem: '532', x: 960, y: kirp ? 2700 : 2250, boy: 2100, f: 1 }); R.koyu(k.koyu, { pay: 6 });
  R.kat(3, 1.1, .8); for (const [x, sg] of [[120, 1], [1800, -1]]) { const a = sg * (.5 + i2 * .25); R.koyu(YOL.poly([[x - 8, 1100], [x + 8, 1100], [x + Math.sin(a) * 900 + 8, 1100 - Math.cos(a) * 900], [x + Math.sin(a) * 900 - 8, 1100 - Math.cos(a) * 900]]), { pay: 3 }); }
}
pp('P103', 4, 'yakin', (R, st) => p103(R, st, false), { iki: [.8, [0, 200, 1920, 600]], sikisiyor: [2.8, [200, 500, 1500, 400]] }, [[0, { x: 960, y: 560, z: 1 }], [4, { x: 960, y: 560, z: 1.04 }]]);
pp('P103y', 4, 'orta', (R, st) => p103(R, st, true), { iki: [.8, [0, 200, 1920, 600]], sikisiyor: [2.8, [200, 500, 1500, 400]] }, [[0, { x: 960, y: 560, z: 1 }], [4, { x: 960, y: 560, z: 1.04 }]]);
