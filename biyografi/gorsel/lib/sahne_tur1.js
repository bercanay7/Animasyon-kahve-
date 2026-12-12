// sahne_tur1.js: Tur 1 deneme sahneleri (olumsuzluk B06–C02 sesi: Elina tarifle kaçıyor → "hep başka bir adla"). Ressamdan bağımsız:
// aynı sahne üç motorda (kolaj, baskı, sessiz film) basılır. Kişi: Elina (yas .32 sabit: yaşlanmayan kadın), imza nesnesi kehribar toka.
// Plan listesi (ölçek sırası): P1 geniş · P2 orta · P3 ayrıntı · [zaman geçişi] · P4 geniş · P5 orta · P6 ayrıntı
'use strict';
const SET = (() => {
  const P = YOL;
  const r0 = rng(7);
  // bulut şeridi: yumuşak, uzun; zamanla kayar
  function bulutlar(R, t, y, n, v, hiz = 8, tohum = 3) { const r = rng(tohum); for (let i = 0; i < n; i++) { const x = ((r() * 2600 + t * hiz * (.6 + r() * .6)) % 2600) - 340, w = 260 + r() * 340, h = 30 + r() * 30, yy = y + r() * 160;
    R.ton(P.sp([[x, yy], [x + w * .3, yy - h], [x + w * .65, yy - h * .7], [x + w, yy], [x + w * .5, yy + h * .3]]), v); } }
  // Prag tepesi: sur, saray kanadı, sivri kuleler (haçsız), sağda hapis kulesi (dikdörtgen, mazgallı, tek yüksek pencere)
  function prag(R, o = {}) {
    const zy = o.zy ?? 700;
    R.ton(P.sp([[-300, zy + 60], [200, zy - 40], [700, zy - 90], [1200, zy - 70], [1700, zy - 30], [2300, zy + 40], [2300, 1400], [-300, 1400]]), .26);   // tepe
    // saray kanadı: uzun yatay blok, pencere sırası
    R.ton(P.rect(380, zy - 260, 760, 190), .2); for (let i = 0; i < 16; i++) R.ton(P.rect(410 + i * 46, zy - 220, 14, 26), .62);
    R.ton(P.poly([[360, zy - 258], [1160, zy - 258], [1110, zy - 300], [410, zy - 300]]), .16);
    // katedral sivrileri (haçsız)
    for (const [x, h, w] of [[720, 330, 70], [830, 300, 62]]) { R.ton(P.rect(x - w / 2, zy - 260 - h * .55, w, h * .55), .14); R.ton(P.poly([[x - w / 2 - 6, zy - 260 - h * .55], [x, zy - 260 - h], [x + w / 2 + 6, zy - 260 - h * .55]]), .12); }
    // hapis kulesi (Daliborka gibi yuvarlak değil; dik dikdörtgen + mazgal)
    const kx = o.kx ?? 1420, kw = 150, kh = 420;
    R.ton(P.rect(kx - kw / 2, zy - kh - 40, kw, kh + 60), .12);
    for (let i = 0; i < 5; i++) R.ton(P.rect(kx - kw / 2 + i * 33, zy - kh - 70, 20, 34), .12);
    return { kx, kw, kh, zy, pencere: [kx - 24, zy - kh + 30, 48, 84], kapi: [kx - 30, zy - 40, 60, 80] };
  }
  // oda: arka duvar, sol kapı, sağ masa + mum + kâğıtlar, yüksek pencere
  function oda(R, t) {
    R.ton(P.rect(-200, -200, 2400, 1500), .62);
    R.ton(P.rect(-200, 820, 2400, 600), .44);                         // döşeme
    R.ton(P.rect(1240, 170, 230, 330), .2); R.ton(P.rect(1252, 182, 206, 306), .36);   // pencere (gece)
    R.cizgi(P.poly([[1355, 182], [1355, 488]], false), 8, .2); R.cizgi(P.poly([[1252, 335], [1458, 335]], false), 8, .2);
    R.ton(P.rect(130, 260, 250, 570), .3); R.ton(P.rect(150, 280, 210, 550), .18);    // kapı (açık, karanlık koridor)
    // raf ve kitaplar
    R.ton(P.rect(1560, 300, 300, 18), .3); for (let i = 0; i < 9; i++) R.ton(P.rect(1572 + i * 30, 300 - 60 - (i % 3) * 14, 22, 60 + (i % 3) * 14), .2 + (i % 2) * .1);
  }
  function masa(R, x, y) { R.ton(P.rect(x - 230, y, 460, 26), .24); R.ton(P.rect(x - 210, y + 26, 24, 250), .24); R.ton(P.rect(x + 186, y + 26, 24, 250), .24); }
  function mum(R, x, y, t) { R.ton(P.rect(x - 9, y - 70, 18, 70), .92); const fl = Math.sin(t * 13) * 2 + Math.sin(t * 7.3) * 1.5; R.vurgu(P.sp([[x, y - 112 + fl], [x + 9, y - 84], [x, y - 72], [x - 9, y - 84]])); R.isik && R.isik(x, y - 90, 240, .35); }
  // el yazısı satırları (okunmaz karalama; uydurma metin yok)
  function yaziSatir(R, x, y, w, n, v = .25, tohum = 1, lh = 34) { const r = rng(tohum); for (let k = 0; k < n; k++) { const pts = []; let xx = x; const ww = w * (.7 + r() * .3);
    while (xx < x + ww) { pts.push([xx, y + k * lh + Math.sin(xx * .09 + k) * 5 + (r() - .5) * 4]); xx += 9 + r() * 6; } R.cizgi(P.sp(pts, false, .6), 3, v); } }
  // çağ zeminleri (P5 zaman şeridi): genişlik 1920'lik pano, x0 kaydırma
  function cag(R, ad, x0) {
    const zy = 860;
    if (ad === '1601') { R.ton(P.rect(x0, -100, 1920, 1300), .7); for (let i = 0; i < 7; i++) { const x = x0 + 60 + i * 270, h = 300 + (i * 97 % 160); R.ton(P.rect(x, zy - h, 200, h), .42 - (i % 2) * .08); R.ton(P.poly([[x - 10, zy - h], [x + 100, zy - h - 140], [x + 210, zy - h]]), .3); for (let j = 0; j < 3; j++) R.ton(P.rect(x + 40 + j * 50, zy - h + 60, 18, 40), .78); } }
    if (ad === '1816') { R.ton(P.rect(x0, -100, 1920, 1300), .66); R.ton(P.rect(x0, 210, 1920, 60), .4); R.ton(P.poly([[x0 + 260, 210], [x0 + 960, 60], [x0 + 1660, 210]]), .46);
      for (let i = 0; i < 9; i++) { const x = x0 + 150 + i * 205; R.ton(P.rect(x, 270, 64, zy - 270), .5); R.ton(P.rect(x - 12, 270, 88, 24), .38); R.ton(P.rect(x - 12, zy - 30, 88, 30), .38); } }
    if (ad === '1870') { R.ton(P.rect(x0, -100, 1920, 1300), .58); for (let i = 0; i < 4; i++) { const x = x0 + 120 + i * 480; R.ton(P.rect(x, 120, 380, zy - 120), .46); for (let j = 0; j < 3; j++) for (let k = 0; k < 2; k++) R.ton(P.rect(x + 50 + k * 170, 180 + j * 190, 110, 130), .7);
      R.cizgi(P.poly([[x - 20, 330], [x + 400, 330]], false), 6, .2); }
      for (let i = 0; i < 4; i++) { const x = x0 + 360 + i * 480; R.ton(P.rect(x - 6, 420, 12, zy - 420), .14); R.ton(P.poly([[x - 26, 420], [x + 26, 420], [x + 18, 370], [x - 18, 370]]), .14); } }
    R.ton(P.rect(x0, zy, 1920, 400), .3);
  }
  return { bulutlar, prag, oda, masa, mum, yaziSatir, cag };
})();

const ELINA = { cins: 'k', yas: .32, imza: 'toka', donem: '1600' };
const fT = t => (RESSAM && RESSAM.pozT ? RESSAM.pozT(t) : t);   // figür zamanı (motorun poz hızı)

// ── P1 geniş: Prag tepesi, hekim kuleye götürülür ──
plan('P1', 0, 'genis', (R, st) => {
  const t = st.t;
  R.kat(0, .2, 0); R.tonGrad ? R.tonGrad(YOL.rect(-400, -400, 2800, 1400), .5, .8, -100, 760) : R.ton(YOL.rect(-400, -400, 2800, 1400), .7); SET.bulutlar(R, t, 60, 7, .86, 14);
  R.kat(1, .45, .4); R.ton(YOL.sp([[-400, 700], [100, 560], [500, 620], [900, 540], [1400, 600], [1900, 520], [2400, 610], [2400, 900], [-400, 900]]), .42);
  R.kat(2, .8, .8); const k = SET.prag(R, {});
  // pencere ışığı: kuleye girişte yanar (kehribar)
  const pw = k.pencere, a = EY(st, 'pencere', .35);
  R.ton(YOL.rect(...pw), .06); if (a > 0) { R.isik(pw[0] + pw[2] / 2, pw[1] + pw[3] / 2, 120, .3 * a); R.vurgu(YOL.rect(pw[0] + 4, pw[1] + 4, pw[2] - 8, pw[3] - 8), a); }
  // kapı: kapanır (attırıyor)
  const kapanma = EY(st, 'kapi', .4); R.ton(YOL.rect(k.kapi[0], k.kapi[1], k.kapi[2], k.kapi[3]), .04 + .1 * kapanma);
  R.kat(3, .8, 1);
  // alay: iki muhafız ve hekim, yolda kuleye yürür (hekimi kelimesiyle başlar)
  const ft = fT(t), t0 = E_(st, 'yuru'), go = clamp((ft - t0) / .25), yolx = 1060 + Math.max(0, ft - t0) * 62;
  for (const [dx, kim] of [[-70, 'm'], [0, 'h'], [70, 'm']]) { const x = Math.min(yolx + dx, k.kx - 40 + dx * .3);
    R.kisi({ x, y: k.zy + 22, boy: 170, yas: kim === 'h' ? .78 : .5, cins: 'e', donem: kim === 'h' ? 'cubbe' : '1600', sapka: kim === 'm' ? 'bere' : null, poz: ft > t0 ? 'yuru' : 'dur', faz: Math.max(0, ft - t0) * 1.6 + (dx > 0 ? .3 : 0), go, baston: false }); }
  R.kat(4, 1.35, .9); R.ton(YOL.sp([[-200, 1120], [120, 900], [300, 960], [520, 1080], [600, 1300], [-200, 1300]]), .1);   // ön plan kaya/çalı
}, { eylem: [{ at: 'B06@hekimi', ad: 'yuru', roiW: [990, 560, 400, 200], p: .8 }, { at: 'B06@kuleye', ad: 'pencere', roiW: [1366, 270, 108, 160], p: .8 }, { at: 'B06@attırıyor', ad: 'kapi', roiW: [1370, 640, 100, 100], p: .8 }],
  kam: [[0, { x: 1080, y: 520, z: 1.0 }], ['B06@kuleye', { x: 1260, y: 460, z: 1.16 }], ['B06@Elina', { x: 1320, y: 440, z: 1.22 }]],
  ust: (g, st) => etiket(g, 'PRAG, 1601', 120, 140, clamp(st.lt / .4) * clamp((3.6 - st.lt) / .4), { px: 60, golge: 'rgba(0,0,0,.6)' }) });

// ── P2 orta: Elina babasının yazılarını alır ve kaçar ──
plan('P2', 'B06@Elina-0.3', 'orta', (R, st) => {
  const t = st.t, ft = fT(t);
  R.kat(0, .6, 0); SET.oda(R, t);
  R.kat(1, .85, .8); SET.masa(R, 1180, 640); SET.mum(R, 1330, 640, t);
  const tAl = E_(st, 'al'), tKac = E_(st, 'kac');
  // masadaki kâğıt tomarı: alınana kadar masada
  if (ft < tAl + .12) { for (const [x, y, w] of [[1080, 626, 120], [1110, 608, 100]]) { R.acik(YOL.P(P => P.roundRect(x, y - 13, w, 26, 13)), 3); R.cizgi(YOL.poly([[x + w * .55, y - 13], [x + w * .55, y + 13]], false), 6, .1); } }
  R.kat(2, 1, 1);
  const uzan = EY({ ...st, t: ft }, 'al', .3), kac = ft > tKac;
  if (!kac) R.kisi({ ...ELINA, x: 880, y: 900, boy: 640, f: 1, kolO: [lerp(.3, 1.25, uzan), lerp(.6, .25, uzan)], kolA: [-.05, .3], elde: ft > tAl + .12 ? 'tomar' : null, basEgim: .12 * uzan });
  else { const u = ft - tKac, x = 880 - u * 520 - u * u * 120; R.kisi({ ...ELINA, x, y: 900, boy: 640, f: -1, poz: 'kos', faz: u * 2.2, elde: 'tomar', ruzgar: .6 }); }
}, { eylem: [{ at: 'B06@alıp', ad: 'al', roiW: [960, 380, 300, 300] }, { at: 'B06@kaçıyor', ad: 'kac', roiW: [600, 240, 520, 680] }],
  kam: [['lt:0', { x: 1000, y: 560, z: 1.08 }], ['B06@kaçıyor', { x: 940, y: 560, z: 1.1 }], ['B07-0.2', { x: 700, y: 560, z: 1.06 }]] });

// ── P3 ayrıntı: tarif ve mühür; "kırılıyor"da mühür çatlar, "imparator"da taç gölgesi kâğıda düşer ──
plan('P3', 'B07-0.35', 'ayrinti', (R, st) => {
  const t = st.t;
  R.kat(0, .5, 0); R.ton(YOL.rect(-300, -300, 2600, 1700), .3);   // masa
  R.kat(1, 1, 1); const kx = 560, ky = 130, kw = 820, kh = 820;
  R.ton(YOL.poly([[kx, ky], [kx + kw, ky + 10], [kx + kw - 8, ky + kh], [kx + 6, ky + kh - 6]]), .92);
  R.yazi('Makropulos', kx + kw / 2, ky + 100, 70, .22, { font: 'italic 600 70px "Cormorant Garamond"' });
  SET.yaziSatir(R, kx + 70, ky + 200, kw - 140, 12, .3, 5);
  // mühür: kehribar mum; kırılıyor → iki yarım + çatlak; halka tarama yok (hedef okunmasın)
  const mx = kx + kw / 2, my = ky + kh - 150, kir = EY(st, 'kir', .35), ac = kir * 22;
  for (const s of [-1, 1]) { const Q = new Path2D(); Q.moveTo(mx + s * ac, my - 64); for (let i = 0; i <= 12; i++) { const a = -Math.PI / 2 + s * Math.PI * i / 12; Q.lineTo(mx + s * ac + Math.cos(a) * 64 * s * s, my + Math.sin(a) * 64); }
    const zz = [[0, 64], [s * 10, 30], [s * -8, 6], [s * 12, -22], [0, -64]]; for (const [x, y] of zz) Q.lineTo(mx + s * ac + x, my + y); Q.closePath(); R.vurgu(Q); }
  R.yazi('M', mx, my + 4, 64, .1, { font: '700 64px "Cormorant Garamond"' });
  // taç gölgesi: imparator → sağ üstten kâğıda kayar
  const tac = EY(st, 'tac', .6, E.out2); if (tac > 0) { R.kat(2, 1.2, 0); const gx = lerp(1700, 1120, tac), gy = lerp(-200, 120, tac); const pts = [[-1, 0], [-1.05, -.9], [-.55, -.45], [-.25, -1.1], [0, -.5], [.25, -1.1], [.55, -.45], [1.05, -.9], [1, 0], [.9, .45], [-.9, .45]];
    R.ton(YOL.poly(pts.map(([x, y]) => [gx + x * 260, gy + y * 220])), .06, .55 * tac); }
}, { eylem: [{ at: 'B07@kırılıyor', ad: 'kir', roiW: [870, 700, 200, 200] }, { at: 'B07@imparator', ad: 'tac', roiW: [800, -100, 1000, 600], p: 1.2 }],
  kam: [['lt:0', { x: 960, y: 560, z: 1.0, r: -.03 }], ['B07@kırılıyor', { x: 970, y: 640, z: 1.12, r: -.02 }], ['B07@imparator', { x: 960, y: 520, z: 1.06, r: 0 }], ['C01', { x: 960, y: 500, z: 1.02, r: .01 }]] });

// ── P4 geniş: zaman akar (sessizlikte zaman geçişi); Elina yola düşer; gökyüzü gün/gece döner, ağaç mevsim değiştirir ──
plan('P4', 'B07+6.6', 'genis', (R, st) => {   // B07 sonundan ~0,6 sn sonra (sessizlikte)
  const t = st.t, ft = fT(t), gun = (t - st.at) / 2.4;   // her 2,4 sn bir gün (zamanın akışı)
  const parl = .5 + .5 * Math.cos(gun * TAU);
  R.kat(0, .2, 0); R.ton(YOL.rect(-400, -400, 2800, 1500), lerp(.18, .82, parl));
  SET.bulutlar(R, t * 6, 80, 6, lerp(.3, .92, parl), 40, 9);
  R.kat(1, .45, .4); R.ton(YOL.sp([[-400, 640], [300, 520], [800, 600], [1300, 500], [1900, 580], [2400, 520], [2400, 900], [-400, 900]]), lerp(.16, .4, parl));
  R.kat(2, .8, .9); R.ton(YOL.rect(-400, 700, 2800, 600), lerp(.12, .3, parl));
  R.ton(YOL.poly([[860, 700], [1060, 700], [1500, 1200], [420, 1200]]), lerp(.3, .55, parl));   // yol
  // ağaç: mevsim (yaprak kütlesi küçülür / büyür)
  const mev = .5 + .5 * Math.sin((t - E_(st, 'mevsim')) * 1.6) * (t > E_(st, 'mevsim') ? 1 : 0), tx = 1560;
  R.ton(YOL.poly([[tx - 14, 720], [tx + 14, 720], [tx + 8, 470], [tx - 8, 470]]), .1); for (const [dx, dy, a] of [[-60, 420, -.6], [70, 400, .5], [0, 360, 0]]) R.cizgi(YOL.poly([[tx, 520], [tx + dx, dy]], false), 10, .1);
  if (mev > .05) R.ton(YOL.ell(tx, 400, 170 * mev + 20, 120 * mev + 14), .14);
  R.kat(3, 1, 1);
  const t0 = E_(st, 'yuru'), u = Math.max(0, ft - t0), yuz = u * .085;
  const x = 960 - u * 22, y = 1010 - yuz * 300, boy = 260 * (1 - yuz * .9);
  R.kisi({ ...ELINA, x, y, boy, f: -1, poz: ft > t0 ? 'yuru' : 'dur', faz: u * 1.4, go: clamp(u / .3), elde: 'tomar', ruzgar: .3 });
}, { tr: { type: 'zaman', dur: .9 }, eylem: [{ at: 'C01@yaşamaya', ad: 'yuru', roiW: [850, 700, 220, 320] }, { at: 'C01@başka', ad: 'mevsim', roiW: [1360, 250, 400, 320], p: .8 }],
  kam: [['lt:0', { x: 960, y: 520, z: 1.12 }], ['C02-0.3', { x: 940, y: 560, z: 1.0 }]] });

// ── P5 orta: zaman şeridi. Elina yerinde yürür, çağlar arkasından akar; her adda zemin ve giysi değişir; o yaşlanmaz ──
const CAGLAR = [['C02@Elina', '1601', '1600', 'ELINA MAKROPULOS', '1601'], ['C02@elyan', '1816', '1816', 'ELLIAN MACGREGOR', '1816'], ['C02@öjenya', '1870', '1870', 'EUGENIA MONTEZ', '']];
plan('P5', 'C02-0.25', 'orta', (R, st) => {
  const t = st.t, ft = fT(t);
  const ts = CAGLAR.map(c => A(c[0]));
  let k = 0; for (let i = 0; i < ts.length; i++) if (t >= ts[i] - .15) k = i;
  const kay = (t - st.at) * 240;                                  // zemin sürekli sağdan sola akar
  R.kat(0, .5, 0);
  // yeni çağ sağdan silerek gelir: sınır, ad kelimesinde ekranın sağ kenarından başlayıp 0,45 sn'de sola geçer
  const wipe = i => E.io2(clamp((t - (ts[i] - .15)) / .45));
  SET.cag(R, CAGLAR[0][1], -((kay) % 1920)); SET.cag(R, CAGLAR[0][1], 1920 - ((kay) % 1920));
  for (let i = 1; i < CAGLAR.length; i++) { const w = wipe(i); if (w <= 0) continue; const xb = W * (1 - w);
    R.klip(xb); SET.cag(R, CAGLAR[i][1], xb - (kay % 480)); SET.cag(R, CAGLAR[i][1], xb + 1920 - (kay % 480)); R.klipBitir(); }
  R.kat(1, 1, 1);
  const donem = CAGLAR[k][2];
  R.kisi({ ...ELINA, donem, x: 900, y: 940, boy: 700, f: -1, poz: 'yuru', faz: ft * 1.2, elde: 'tomar', ruzgar: .25 });
}, { eylem: [{ at: 'C02@elyan', ad: 'ad2', roiW: [1200, 0, 700, 860], p: .5 }, { at: 'C02@öjenya', ad: 'ad3', roiW: [1200, 0, 700, 860], p: .5 }, { at: 'C02@baş', ad: 'harf', roi: [100, 100, 760, 100] }],
  kam: [['lt:0', { x: 960, y: 540, z: 1.04 }], ['C02@aynı', { x: 940, y: 520, z: 1.1 }]],
  ust: (g, st) => {
    const t = st.t; let k = 0; CAGLAR.forEach((c, i) => { if (t >= A(c[0]) - .1) k = i; });
    const c = CAGLAR[k], a = clamp((t - A(c[0]) + .1) / .25), harf = clamp((t - A('C02@baş')) / .3);
    // ad etiketi: baş harfler E ve M "baş harfler"de vurgu rengine döner
    const [ad, soyad] = c[3].split(' '); const px = 64, x = 120, y = 150;
    g.save(); g.font = YAZI.font(px); g.letterSpacing = '6px'; g.textBaseline = 'middle'; g.globalAlpha = a; g.shadowColor = 'rgba(0,0,0,.65)'; g.shadowBlur = 14;
    let xx = x; const parca = (s, vur) => { g.fillStyle = vur && harf > 0 ? `rgba(226,156,60,${1})` : '#efe6d2'; g.fillText(s, xx, y); xx += g.measureText(s).width; };
    parca(ad[0], true); parca(ad.slice(1) + ' ', false); parca(soyad[0], true); parca(soyad.slice(1), false);
    if (c[4]) { g.font = YAZI.font(52); g.fillStyle = '#efe6d2'; g.fillText(c[4], x, y + 74); }
    g.restore();
  } });

// ── P6 ayrıntı: belgeler; E ve M damgası; "üç yüz yıl"da kamera geri çekilir: yığın ──
plan('P6', 'C02@E-0.45', 'ayrinti', (R, st) => {
  const t = st.t;
  R.kat(0, .5, 0); R.ton(YOL.rect(-1500, -1500, 5000, 4000), .3);
  // geri çekilince görünen yığın: çevrede çok sayıda belge
  R.kat(1, 1, .7); const r = rng(21); for (let i = 0; i < 46; i++) { const a = r() * TAU, d = 700 + r() * 900, x = 960 + Math.cos(a) * d * 1.3, y = 540 + Math.sin(a) * d * .8, rr = (r() - .5) * .8, w = 420, h = 300;
    const pts = [[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2]].map(([px, py]) => [x + px * Math.cos(rr) - py * Math.sin(rr), y + px * Math.sin(rr) + py * Math.cos(rr)]); R.ton(YOL.poly(pts), .78 + r() * .14); }
  R.kat(2, 1, 1);
  const belge = [['Elina Makropulos', 640, 420, -.12], ['Ellian MacGregor', 1240, 400, .09], ['Eugenia Montez', 960, 700, -.03]];
  for (const [ad, x, y, rr] of belge) { const w = 560, h = 360; const pts = [[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2, h / 2], [-w / 2, h / 2]].map(([px, py]) => [x + px * Math.cos(rr) - py * Math.sin(rr), y + px * Math.sin(rr) + py * Math.cos(rr)]);
    R.ton(YOL.poly(pts), .93); SET.yaziSatir(R, x - 210, y - 110, 420, 4, .45, ad.length, 30); R.yazi(ad, x, y + 90, 50, .15, { font: 'italic 600 50px "Cormorant Garamond"', rot: rr }); }
  // E. M. damgası: kelimesinde basılır (ölçek 1.4 → 1, saydamlık)
  R.kat(3, 1, 0);
  for (const [h, ad, x] of [['E', 'E', 820], ['M', 'M', 1100]]) { const u = EY(st, ad, .18, E.out2); if (u <= 0) continue; const s = lerp(1.5, 1, u);
    R.yazi(h, x, 560, 300 * s, 0, { font: `700 ${Math.round(300 * s)}px "Cormorant Garamond"`, vurgu: true }); }
}, { eylem: [{ at: 'C02@E', ad: 'E', roiW: [700, 420, 240, 280] }, { at: 'C02@M', ad: 'M', roiW: [980, 420, 240, 280] }, { at: 'C02@üç', ad: 'geri', roi: [0, 0, 1920, 1080], kamera: true }],
  kam: [['lt:0', { x: 960, y: 560, z: 1.12 }], ['C02@üç', { x: 960, y: 560, z: 1.08 }], ['C02@diyor', { x: 960, y: 560, z: .42 }]] });
