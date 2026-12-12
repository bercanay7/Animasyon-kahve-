// sahne_tur5.js: Tur 5 = Tur 1'in sesi ve plan listesi, bütün turların kurallarıyla yeniden (önce/sonra karşılaştırması). Kaynak: sahne_tur1.js
// Değişiklikler: imza atkı; kamera eylemden önce durur; renk olayı karanlıktan ışığa; bir kelime bir eylem (kapı ve kaçış ayrı eylem değil);
// kol bel/masa hizasında bükük uzanır; taç gölgesi kâğıda yerinde düşer (kadraj dışından kaymaz); mevsim tek vuruşta; zaman şeridi sayfa + yıl damgası + şerit etiket.
// (eski başlık) sahne_tur1.js: Tur 1 deneme sahneleri (olumsuzluk B06–C02 sesi: Elina tarifle kaçıyor → "hep başka bir adla"). Ressamdan bağımsız:
// aynı sahne üç motorda (kolaj, baskı, sessiz film) basılır. Kişi: Elina (yas .32 sabit: yaşlanmayan kadın), imza nesnesi kehribar toka.
// Plan listesi (ölçek sırası): P1 geniş · P2 orta · P3 ayrıntı · [zaman geçişi] · P4 geniş · P5 orta · P6 ayrıntı
'use strict';
// SET (Tur 1 setleri) lib/setler.js'e taşındı (Tur 2).

const ELINA = { cins: 'k', yas: .32, imza: 'atki', donem: '1600' };
const once = (at, d = .35) => at + '-' + d;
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
  const kapanma = EY(st, 'pencere', .4); R.ton(YOL.rect(k.kapi[0], k.kapi[1], k.kapi[2], k.kapi[3]), .04 + .1 * kapanma);
  R.kat(3, .8, 1);
  // alay: iki muhafız ve hekim, yolda kuleye yürür (hekimi kelimesiyle başlar)
  const ft = fT(t), t0 = E_(st, 'yuru'), go = clamp((ft - t0) / .25), yolx = 1060 + Math.max(0, ft - t0) * 62;
  for (const [dx, kim] of [[-70, 'm'], [0, 'h'], [70, 'm']]) { const x = Math.min(yolx + dx, k.kx - 40 + dx * .3);
    R.kisi({ x, y: k.zy + 22, boy: 170, yas: kim === 'h' ? .78 : .5, cins: 'e', donem: kim === 'h' ? 'cubbe' : '1600', sapka: kim === 'm' ? 'bere' : null, poz: ft > t0 ? 'yuru' : 'dur', faz: Math.max(0, ft - t0) * 1.6 + (dx > 0 ? .3 : 0), go, baston: false }); }
  R.kat(4, 1.35, .9); R.ton(YOL.sp([[-200, 1120], [120, 900], [300, 960], [520, 1080], [600, 1300], [-200, 1300]]), .1);   // ön plan kaya/çalı
}, { eylem: [{ at: 'B06@hekimi', ad: 'yuru', roiW: [990, 560, 400, 200], p: .8 }, { at: 'B06@kuleye', ad: 'pencere', roiW: [1366, 270, 108, 160], p: .8 }],
  kam: [[0, { x: 1080, y: 520, z: 1.0 }], [once('B06@kuleye'), { x: 1250, y: 460, z: 1.15 }], ['B06@Elina', { x: 1290, y: 450, z: 1.19 }]],
  ust: (g, st) => etiket(g, 'PRAG · 1601', 120, 140, clamp(st.lt / .4) * clamp((3.6 - st.lt) / .4), { px: 60, golge: 'rgba(0,0,0,.6)' }) });   // Tur 7: bütün filmde tek biçim 'PRAG · 1601'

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
  if (!kac) R.kisi({ ...ELINA, x: 960, y: 900, boy: 640, f: 1, kolO: [lerp(.3, .95, uzan), lerp(.6, .35, uzan)], kolA: [-.05, .3], elde: ft > tAl + .12 ? 'tomar' : null, basEgim: .2 * uzan, egim: .08 * uzan });   // masaya, bel altına uzanır
  else { const u = ft - tKac, x = 960 - u * 520 - u * u * 120; R.kisi({ ...ELINA, x, y: 900, boy: 640, f: -1, poz: 'kos', faz: u * 2.2, elde: 'tomar', ruzgar: .6 }); }
}, { eylem: [{ at: 'B06@alıp', ad: 'al', roiW: [1000, 480, 300, 260] }, { at: 'B06@kaçıyor', ad: 'kac', roiW: [600, 240, 520, 680], olcme: true }],
  kam: [['lt:0', { x: 1000, y: 560, z: 1.08 }], [once('B06@alıp'), { x: 1020, y: 560, z: 1.12 }], ['B06@kaçıyor', { x: 1010, y: 560, z: 1.12 }], ['B07-0.2', { x: 760, y: 560, z: 1.06 }, E.out2]] });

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
  const tac = EY(st, 'tac', .3); if (tac > 0) { R.kat(2, 1.2, 0); const gx = 1140, gy = 360; /* yerinde koyulaşır: kadraj dışından kayan nesne geç okunuyordu */ const pts = [[-1, 0], [-1.05, -.9], [-.55, -.45], [-.25, -1.1], [0, -.5], [.25, -1.1], [.55, -.45], [1.05, -.9], [1, 0], [.9, .45], [-.9, .45]];
    R.ton(YOL.poly(pts.map(([x, y]) => [gx + x * 260, gy + y * 220])), .06, .55 * tac); }
}, { eylem: [{ at: 'B07@kırılıyor', ad: 'kir', roiW: [870, 700, 200, 200] }, { at: 'B07@imparator', ad: 'tac', roiW: [860, 120, 560, 340], p: 1.2 }],
  kam: [['lt:0', { x: 960, y: 560, z: 1.0, r: -.03 }], [once('B07@kırılıyor'), { x: 970, y: 640, z: 1.12, r: -.02 }], ['B07@kırılıyor+0.5', { x: 970, y: 636, z: 1.13, r: -.02 }], [once('B07@imparator'), { x: 960, y: 540, z: 1.06, r: 0 }], ['C01', { x: 960, y: 520, z: 1.03, r: .01 }]] });

// ── P4 geniş: zaman akar (sessizlikte zaman geçişi); Elina yola düşer; gökyüzü gün/gece döner, ağaç mevsim değiştirir ──
plan('P4', 'B07+6.6', 'genis', (R, st) => {   // B07 sonundan ~0,6 sn sonra (sessizlikte)
  const t = st.t, ft = fT(t), gun = (t - st.at) / 2.4;   // her 2,4 sn bir gün (zamanın akışı)
  const parl = .5 + .5 * Math.cos(gun * TAU * .5);   // gök yavaş
  R.kat(0, .2, 0); R.ton(YOL.rect(-400, -400, 2800, 1500), lerp(.18, .82, parl));
  SET.bulutlar(R, t * 6, 80, 6, lerp(.3, .92, parl), 40, 9);
  R.kat(1, .45, .4); R.ton(YOL.sp([[-400, 640], [300, 520], [800, 600], [1300, 500], [1900, 580], [2400, 520], [2400, 900], [-400, 900]]), lerp(.16, .4, parl));
  R.kat(2, .8, .9); R.ton(YOL.rect(-400, 700, 2800, 600), lerp(.12, .3, parl));
  R.ton(YOL.poly([[860, 700], [1060, 700], [1500, 1200], [420, 1200]]), lerp(.3, .55, parl));   // yol
  // ağaç: mevsim (yaprak kütlesi küçülür / büyür)
  const mev = 1 - EY(st, 'mevsim', .45), tx = 1560;   // başka'da yapraklar tek vuruşta döner (yavaş sinüs görünmüyordu)
  R.ton(YOL.poly([[tx - 14, 720], [tx + 14, 720], [tx + 8, 470], [tx - 8, 470]]), .1); for (const [dx, dy, a] of [[-60, 420, -.6], [70, 400, .5], [0, 360, 0]]) R.cizgi(YOL.poly([[tx, 520], [tx + dx, dy]], false), 10, .1);
  if (mev > .05) R.ton(YOL.ell(tx, 400, 190 * mev, 130 * mev), .14);   /* yaprak kalmayınca top yok: direkte baş okunuyordu */
  R.kat(3, 1, 1);
  const t0 = E_(st, 'yuru'), u = Math.max(0, ft - t0), yuz = u * .085;
  const x = 960 - u * 22, y = 1010 - yuz * 300, boy = 260 * (1 - yuz * .9);
  R.kisi({ ...ELINA, x, y, boy, f: -1, poz: ft > t0 ? 'yuru' : 'dur', faz: u * 1.4, go: clamp(u / .3), elde: 'tomar', ruzgar: .3 });
}, { tr: { type: 'zaman', dur: .9 }, eylem: [{ at: 'C01@yaşamaya', ad: 'yuru', roiW: [850, 700, 220, 320] }, { at: 'C01@başka', ad: 'mevsim', roiW: [1360, 250, 400, 320], p: .8 }],
  kam: [['lt:0', { x: 960, y: 520, z: 1.12 }], ['C02-0.3', { x: 940, y: 560, z: 1.0 }]] });

// ── P5 orta: zaman şeridi v2 (Tur 3b'den: sayfa + yıl damgası + şerit etiket) ──
// yıl damgası (üst katman, ekrana sabit): s yazı, ta vurma anı, tb kalkış anı
function yilDamga(R, s, t, ta, tb, o = {}) { if (t < ta || t > tb + .3) return; R.kat(5, 0, .5); const sön = clamp((tb + .3 - t) / .3);
  BSET.damga(R, s, o.x ?? 330, o.y ?? 190, t, ta, { px: o.px || 112, v: .1, rot: o.rot ?? -.06 }); if (sön < 1) R.ton(YOL.rect(0, 0, 1, 1), .5, 0); }
const CAG2 = [['C02@elina', '1601', '1600', 'ELINA MAKROPULOS', '1601'], ['C02@elyan', '1816', '1816', 'ELLIAN MACGREGOR', '1816'], ['C02@öjenya', '1870', '1870', 'EUGENIA MONTEZ', '']];
plan('P5', 'C02-0.25', 'orta', (R, st) => {
  const t = st.t, ft = fT(t), ts = CAG2.map(c => A(c[0])); let k = 0; ts.forEach((x, i) => { if (t >= x - .05) k = i; });
  const kay = (t - st.at) * 200;
  R.kat(0, .5, 0); SET.cag(R, CAG2[0][1], -(kay % 1920)); SET.cag(R, CAG2[0][1], 1920 - (kay % 1920));
  for (let i = 1; i < CAG2.length; i++) { const w = E.out3(clamp((t - ts[i] + .05) / .35)); if (w <= 0) continue; const xb = W * (1 - w);
    R.kat(1 + i, .5, 1); R.klip(xb); SET.cag(R, CAG2[i][1], xb - (kay % 480)); SET.cag(R, CAG2[i][1], xb + 1920 - (kay % 480)); R.klipBitir(); }
  R.kat(4, 1, 1); R.kisi({ ...ELINA, donem: CAG2[k][2], x: 900, y: 940, boy: 700, f: -1, poz: 'yuru', surun: true, faz: ft * 1.1, elde: 'tomar' });
  for (let i = 0; i < CAG2.length; i++) if (CAG2[i][4]) yilDamga(R, CAG2[i][4], t, ts[i], (ts[i + 1] ?? ts[i] + 2.6) - .1);
}, { eylem: [{ at: 'C02@elyan', ad: 'ad2', roiW: [1200, 0, 700, 860], p: .5 }, { at: 'C02@öjenya', ad: 'ad3', roiW: [1200, 0, 700, 860], p: .5 }, { at: 'C02@baş', ad: 'harf', roi: [100, 272, 820, 116] }],
  kam: [['lt:0', { x: 960, y: 540, z: 1.04 }], ['C02@aynı', { x: 940, y: 520, z: 1.1 }]],
  ust: (g, st) => {
    const t = st.t; let k = 0; CAG2.forEach((c, i) => { if (t >= A(c[0]) - .05) k = i; });
    const c = CAG2[k], a = clamp((t - A(c[0]) + .05) / .2), harf = E.out3(clamp((t - A('C02@baş')) / .25));
    const [ad, soyad] = c[3].split(' '), px = 66, x = 120, y = 330;   // damganın altında
    g.save(); g.font = YAZI.font(px); g.letterSpacing = '6px'; g.textBaseline = 'middle'; g.globalAlpha = a;
    { const w = g.measureText(c[3]).width * 1.12 + 60; g.fillStyle = 'rgba(28,22,17,.92)'; g.fillRect(x - 24, y - 48, w, 104); }   // koyu kâğıt şerit: kayan zeminde okunur (Tur 3 bulgu 6)
    let xx = x; const parca = (s, vur) => { const sc = vur ? 1 + .35 * harf : 1; g.save(); g.translate(xx, y); g.scale(sc, sc); g.fillStyle = vur ? (harf > 0 ? 'rgb(240,160,48)' : '#efe6d2') : `rgba(239,230,210,${1 - .78 * harf})`; g.fillText(s, 0, 0); g.restore(); xx += g.measureText(s).width * sc; };   // Tur 6: ad söner, baş harfler kalır (parlaklık olayı)
    parca(ad[0], true); parca(ad.slice(1) + ' ', false); parca(soyad[0], true); parca(soyad.slice(1), false);
    if (harf > 0) { g.fillStyle = 'rgb(232,150,40)'; g.fillRect(x, y + 46, (xx - x) * harf, 8); }   // baş harfler: altı çizilir (parlaklık olayı)
    g.restore(); } });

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
  kam: [['lt:0', { x: 960, y: 560, z: 1.12 }], ['C02@üç', { x: 960, y: 560, z: 1.14 }], ['C02@diyor', { x: 960, y: 560, z: .42 }, E.out3]] });
