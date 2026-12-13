// Theodora tam film animatiği, C bölümü "Sahne" (P022-P029; film 76,87-115,01 sn). Zaman ve çapalar zaman/film.js'ten (pf).
// Bütün üst düzey adlar C_ önekli (sahne_b.js / sahne_d.js ile çakışmasın). Kaynak satırları: cekim.md "### C. Sahne"; Sabit 2 (kurdele istisnası),
// Sabit 3 (yüz yok, el yok; giysi kaymaz), Sabit 4-5 (Gizli Tarih kaydı: belge zemini + kodeks kenarı), Sabit 7 (P024 gündüz, cinsel ima yok).
'use strict';
// ── ortak (yalnız bu bölüm) ──
const C_MANTO = [56, 44, 36], C_ATKI = [198, 182, 150];   // kısa sahne mantosu koyu ve doygunluksuz (VURGU değil); çocuk atkısı açık kâğıt
const C_rgb = (a, b, u) => `rgb(${a.map((x, i) => Math.round(lerp(x, b[i], clamp(u)))).join(',')})`;
// genç kız (sahne yılları): koyu kâğıt siluet; imza atkı (u 0) → kısa manto (u 1); kurd: saçta kurdele (Theodora, P043'e kadar)
function C_kiz(R, o, u = 1, kurd = false) {
  const yas = o.yas ?? .3, cocuk = o.donem ? o.donem === 'cocuk' : u < .5, imza = 'imza' in o ? o.imza : (u < .5 ? 'atki' : 'manto');
  const k = KISI.yap({ cins: 'k', ...o, yas, donem: cocuk ? 'cocuk' : '532', sac: cocuk ? undefined : 'topuz', imza });
  R.koyu(k.koyu, { pay: o.pay }); if (k.ic.l.length) R.ic(k.ic, Math.max(1.4, k.boy * .0042));
  // kısa manto: kalçaya iner; ön kenar bele dek dikey, sonra arkaya çapraz (kemer ve yatay çizgi yok): eğik kırpma
  const f = o.f || 1, S = k.boy, X = o.x, Y = o.y, kirp = imza === 'manto' && !o.uzun;
  if (kirp) R.klipYol(YOL.poly([[X + f * S, Y - S * 2], [X + f * S, Y - S * .6], [X + f * S * .06, Y - S * .5], [X - f * S, Y - S * .3], [X - f * S, Y - S * 2]]));
  if (k.vurgu.l.length) { const e = R.VURGU; R.VURGU = imza === 'atki' ? C_rgb(C_ATKI, C_ATKI, 0) : C_rgb(C_MANTO, C_MANTO, 0); R.vurgu(k.vurgu); R.VURGU = e; }
  if (k.ic2.l.length) { const e = R.IC_RENK; R.IC_RENK = 'rgba(30,16,12,.55)'; R.ic(k.ic2, Math.max(1.2, k.boy * .0036)); R.IC_RENK = e; }
  if (kirp) R.klipBitir();
  if (kurd) kurdele(R, k, f);
  return k; }
// katmanın ton tuvaline serbest dolgu (gölge, ışık hüzmesi): kirli bayrağı R.ton(..., 0) ile kalkar
function C_dol(R, paths, renk, blur = 0) { R.ton(YOL.rect(0, 0, 1, 1), .5, 0); const g = R.g(); g.save(); g.fillStyle = renk; if (blur) g.filter = `blur(${blur}px)`; for (const p of (paths.l || paths)) g.fill(p); g.restore(); }
const C_mat = (P, m) => { const q = new Path2D(); q.addPath(P, m); return q; };
// ayı silueti (HIPO.ayi geometrisi; yol olarak: gölge için)
function C_ayi(x, y, s, f, faz = 0) { const P = YOL, q = [], X = v => x + v * s * f, Y = v => y - v * s;
  q.push(P.sp([[X(-.62), Y(.34)], [X(-.66), Y(.52)], [X(-.52), Y(.68)], [X(-.22), Y(.74)], [X(.08), Y(.82)], [X(.3), Y(.76)], [X(.46), Y(.64)], [X(.52), Y(.46)], [X(.36), Y(.32)], [X(0), Y(.3)], [X(-.36), Y(.32)]], true, .8));   // gövde + omuz kamburu
  q.push(P.ell(X(.62), Y(.6), .17 * s, .15 * s));   // baş (iri)
  q.push(P.sp([[X(.7), Y(.66)], [X(.9), Y(.58)], [X(.97), Y(.52)], [X(.92), Y(.47)], [X(.7), Y(.5)]], true, .7));   // burun
  q.push(P.ell(X(.55), Y(.76), .06 * s, .055 * s)); q.push(P.ell(X(.68), Y(.75), .05 * s, .05 * s));   // kulaklar
  for (const [lx, ph] of [[-.5, 0], [-.3, .5], [.18, .5], [.36, 0]]) { const sw = Math.sin(faz * TAU + ph * TAU) * .06 * s; q.push(P.sp([[X(lx - .08), Y(.4)], [X(lx + .08), Y(.4)], [X(lx + .08) + sw, Y(.02)], [X(lx + .1) + sw, Y(0)], [X(lx - .09) + sw, Y(0)]], true, .5)); }
  return q; }
// yırtık kâğıt kesiği (afiş; yazı yok: yalnız silik fırça izleri)
function C_yirtik(x, y, w, h, tohum) { const r = rng(tohum), pts = [];
  for (let i = 0; i <= 6; i++) pts.push([x - w / 2 + w * i / 6, y - h / 2 + (r() - .5) * 14]);
  for (let i = 0; i <= 5; i++) pts.push([x + w / 2 + (r() - .5) * 18, y - h / 2 + h * i / 5]);
  for (let i = 6; i >= 0; i--) pts.push([x - w / 2 + w * i / 6, y + h / 2 + (r() - .3) * 26]);
  for (let i = 5; i >= 0; i--) pts.push([x - w / 2 + (r() - .5) * 16, y - h / 2 + h * i / 5]);
  return YOL.poly(pts); }
// kodeks kenarı (Gizli Tarih kaydı, Sabit 5): ekrana sabit sol şerit (p 0)
function C_kayit(R, t) { R.kat(8, 0, .8); SAYFA.kodeksKenar(R, 118, -30, 1140, t, { w: 150, tohum: 12 }); }

// ── HARİTA (P026, P028): üslup haritası, doğru coğrafya (boylam/enlem → dünya; yazı yok). Konstantinopolis (1465, 35), Kirene/Libya (520, 805), İskenderiye (1586, 988) ──
const C_HAR = (() => { const P = YOL;
  const asya = P.sp([[-700, 1600], [-700, 990], [60, 1000], [200, 1030], [330, 1010], [380, 930], [440, 850], [520, 805], [620, 815], [700, 860], [800, 905], [950, 935], [1150, 955], [1350, 968], [1500, 978], [1586, 988], [1640, 972], [1700, 955], [1760, 965], [1900, 985], [2100, 990], [2230, 975],
    [2255, 880], [2270, 760], [2290, 640], [2320, 540], [2380, 496], [2420, 482], [2395, 464], [2330, 462], [2150, 478], [1950, 468], [1780, 430], [1690, 445], [1560, 480], [1400, 470], [1270, 462], [1230, 410], [1250, 340], [1200, 270], [1170, 200], [1130, 160], [1250, 135], [1390, 112], [1462, 74], [1488, 42],
    [1600, -10], [1900, -40], [3600, -60], [3600, 1600]], true, .35);
  const avrupa = P.sp([[-700, -900], [3600, -900], [3600, -480], [1700, -470], [1560, -250], [1494, 4], [1458, 30], [1380, 52], [1250, 84], [1150, 108], [1085, 124], [1000, 114], [880, 130], [760, 150], [700, 175], [720, 250], [745, 300], [725, 340], [650, 330], [600, 362], [560, 420], [500, 452], [440, 420], [410, 360], [380, 270], [330, 180],
    [250, 120], [120, 90], [40, 130], [-20, 160], [-80, 230], [-160, 320], [-250, 370], [-330, 330], [-300, 250], [-400, 120], [-700, 0]], true, .35);
  const adalar = [P.ell(900, 600, 150, 22, -.05), P.ell(2020, 620, 78, 22, -.15), P.ell(1385, 512, 20, 11, .3), P.ell(1180, 300, 22, 12, .5), P.ell(1120, 230, 16, 10, 0)];
  const ctx = makeCanvas(4, 4).getContext('2d'), deniz = (x, y) => !ctx.isPointInPath(asya, x, y) && !ctx.isPointInPath(avrupa, x, y) && !adalar.some(a => ctx.isPointInPath(a, x, y));
  const dalgalar = []; { const r = rng(61); for (let i = 0; i < 400 && dalgalar.length < 120; i++) { const x = -300 + r() * 3000, y = -100 + r() * 1150; if (deniz(x, y) && deniz(x + 40, y) && deniz(x - 10, y)) dalgalar.push([x, y, r()]); } }
  // zemin: belge kâğıdı (deniz) + kara (açık ton kesik) + kıyı çizgisi + dalga kesikleri (baştan kıpırdar)
  function ciz(R, t, o = {}) {
    R.kat(0, 1, 0); SAYFA.zemin(R, -400, -500, 3700, 1950, 1, { tohum: 9 });
    R.kat(1, 1, .5); for (const L of [asya, avrupa, ...adalar]) R.ton(L, .6, 1, { kw: 4 });
    for (const L of [asya, avrupa, ...adalar]) R.cizgi(L, 3.5, .3, .8);
    R.kat(2, 1, 0); for (const [x, y, ph] of dalgalar) { const dx = Math.sin(t * 1.3 + ph * 9) * 6; R.cizgi(P.sp([[x + dx - 22, y], [x + dx - 8, y - 6], [x + dx + 6, y], [x + dx + 20, y - 6]], false, .8), 2.2, .5, .55); }
    if (o.isikKiyi) { const g = o.isikKiyi; R.kat(2, 1, 0); R.cizgi(P.sp([[330, 1010], [380, 930], [440, 850], [520, 805], [620, 815], [700, 860]], false, .35), 9, .95, .85 * g); R.isik(520, 830, 160, .5 * g); }
  }
  // Konstantinopolis silueti: kubbesiz, düz ve kırma çatılar, alçak sur (küçük)
  function baskent(x, y, s = 1) { const q = [], r = rng(4); let xx = x - 52 * s; while (xx < x + 52 * s) { const w = (10 + r() * 12) * s, h = (10 + r() * 18) * s; q.push(r() < .5 ? P.poly([[xx, y], [xx, y - h], [xx + w / 2, y - h - w * .3], [xx + w, y - h], [xx + w, y]]) : P.rect(xx, y - h, w, h)); xx += w + 2 * s; }
    q.push(P.rect(x - 56 * s, y - 6 * s, 112 * s, 8 * s)); return q; }
  // İskenderiye feneri (Pharos): alçak, kalın, üç basamak (ince kule ya da minare okunmasın: Ön sınama 1)
  // kâğıt etiket (yer adı; Türkçe büyük harf, Bebas): sayfaya yapıştırılmış açık şerit
  function etiket(R, ad, x, y, px = 52, a = 1) { if (a <= 0) return; const s = trBuyuk(ad), g = R.g(); g.save(); g.font = `400 ${px}px "Bebas Neue"`; g.letterSpacing = '3px'; const w = g.measureText(s).width + px * .8; g.restore();
    R.ton(P.poly([[x - w / 2, y - px * .62], [x + w / 2, y - px * .66], [x + w / 2 + 3, y + px * .6], [x - w / 2 - 2, y + px * .64]]), .93, a, { kw: 3 }); R.yazi(s, x, y + px * .04, px, .14, { font: `400 ${px}px "Bebas Neue"`, a }); }
  function fener(x, y, s = 1) { const T = (w0, w1, y0, y1) => P.poly([[x - w0 * s, y - y0 * s], [x + w0 * s, y - y0 * s], [x + w1 * s, y - y1 * s], [x - w1 * s, y - y1 * s]]);
    return [T(22, 18, 0, 56), T(23, 23, 54, 60), T(14, 11, 60, 98), T(15, 15, 96, 101), T(9, 7, 101, 126)]; }   /* v9 (merkez): Pharos ince ve uzun; üç kademe yukarı doğru incelir (kare, sekizgen, silindir), aralarında dar çıkıntı; boy ≈ taban eninin 3 katı; düz tepe, sivri uç yok */
  const FENER_TEPE = 126;   /* fener(…, s) tepesi: y - 126 s (alev buraya oturur) */
  return { ciz, baskent, fener, deniz, etiket, FENER_TEPE };
})();

// ═══ C. Sahne ═══
// P022 (76,87; 5,53 sn) orta: kumda üç kız; `büyüyünce` yaş geçişi (0 → 0,3; atkı kısa mantoya uzar); `sahnede` ahşap sahne kâğıdı soldan kayıp kumu örter, kardeşler arka kademeye; `başlıyor` yan kanattan ışık (sağ üst)
pf('P022', (R, st) => { const t = st.t, b = ey(st, 'buyuyunce', 1.2, E.io2), s = ey(st, 'sahnede', .6, E.out3), l = ey(st, 'basliyor', .5);
  R.havuz(lerp(900, 1080, l), lerp(560, 480, l), lerp(1150, 950, l), { kar: lerp(.38, .55, l), isi: lerp(.12, .3, l), renk: '255,222,170', parla: l > 0 ? { x: 1660, y: 60, r: 220, a: .55 * l } : undefined });
  R.kenarIsik({ katlar: [3, 4], d: 4, r: 1500, a: lerp(.5, 1, Math.max(l, .3 * (1 - s))), x: lerp(-100, 1800, l), y: lerp(560, 0, l) });
  HIPO.kumDuzey(R, t, { tribun: 'soluk', zy: 600 });
  if (s < 1) { R.kat(5, 1.1, 0); HIPO.kumTozu(R, t, 760, 1040, .8 * (1 - s)); }
  // sahne kâğıdı (tek parça: arka tahta duvar + kanat perdesi + tahta döşeme), soldan kayar
  if (s > 0) { const dx = -2900 * (1 - s); R.kat(2, .8, .9); const P = YOL;
    R.ton(P.rect(-900 + dx, -500, 3800, 1120), .24, 1, { kw: 6 });
    for (let i = -8; i < 26; i++) R.cizgi(P.poly([[i * 110 + dx, -500], [i * 110 + dx, 610]], false), 3, .16, .7);
    R.ton(P.sp([[1480 + dx, -100], [1900 + dx, -100], [1880 + dx, 620], [1560 + dx, 620], [1610 + dx, 300]], true, .7), .36, 1, { kw: 3 });   // kanat perdesi (sağ)
    R.ton(P.rect(-900 + dx, 600, 3800, 900), .48, 1, { kw: 6 });
    for (let k = 0; k < 7; k++) R.cizgi(P.poly([[-900 + dx, 610 + k * k * 9 + k * 30], [2900 + dx, 610 + k * k * 9 + k * 30]], false), 2, .34, .6);
    R.ton(P.rect(-900 + dx, 600, 3800, 14), .3, 1, { kenar: false }); }
  // üç kız: Komito (büyük, sol), Theodora (orta), Anastasia (küçük, sağ); yaş geçişi birlikte; sahnede kardeşler arka kademede, dağınık
  const bt = b, KZ = [{ x: lerp(600, 700, s), y: lerp(960, 885, s), boy: 760 * lerp(1, .8, s), f: 1, y0: .07, y1: .36 }, { x: lerp(1330, 1250, s), y: lerp(960, 905, s), boy: 700 * lerp(1, .84, s), f: -1, y0: 0, y1: .24 }];
  R.kat(3, 1, .8); for (const z of KZ) { temasGolge(R, z.x, z.y + 2, z.boy * .09, 9); C_kiz(R, { x: z.x, y: z.y, boy: z.boy, f: z.f, yas: lerp(z.y0, z.y1, bt), imza: bt < .5 ? null : 'manto', ruzgar: .15 * Math.sin(t * 1.3 + z.x) }, bt); }
  R.kat(4, 1, .85); temasGolge(R, 960, 962, 70, 10); C_kiz(R, { x: 960, y: 960, boy: 780, f: 1, yas: lerp(0, .3, bt), basEgim: .03 * Math.sin(t * .9), ruzgar: .2 * Math.sin(t * 1.1) }, bt, true);
  // `başlıyor`: yan kanattan ışık hüzmesi + hüzmede toz
  if (l > 0) { R.kat(2, .8, .9); const hz = YOL.poly([[1500, -200], [1980, -200], [1260, 1000], [560, 1000]]); C_dol(R, [hz], `rgba(255,232,190,${.2 * l})`, 6);
    const r = rng(23); for (let i = 0; i < 40; i++) { const u = r(), v = r(), yy = lerp(-150, 980, (u + t * .03 * (1 + r())) % 1), xx = lerp(lerp(1500, 560, (yy + 200) / 1200), lerp(1980, 1260, (yy + 200) / 1200), v); R.isik(xx, yy, 5, .5 * l); } }
}, { buyuyunce: [440, 180, 1040, 820], sahnede: [0, 120, 1920, 900], basliyor: [1100, 0, 820, 700] },
  [[0, { x: 960, y: 560, z: 1 }], ['@buyuyunce', { x: 960, y: 556, z: 1.015 }, E.out3], ['@sahnede', { x: 966, y: 550, z: 1.04 }], [1, { x: 990, y: 545, z: 1.07 }]]);

// P023 (82,40; 4,76 sn) geniş: ahşap sahne, perde dalgalanıyor, önde seyirci şeritleri; `komedyen` perde açılır, ışık yalnız ona; `Taklit` arka perdedeki gölgesi ayıya döner, mantosunu bir kez savurur; `güldürüyor` seyircide baş dalgası
pf('P023', (R, st) => { const t = st.t, k = ey(st, 'komedyen', .6), tk = ey(st, 'taklit', .55, E.io2), sv = clamp((fT(t) - E_(st, 'taklit')) / .8), gu = clamp((t - E_(st, 'gulduruyor')) / 1.1), P = YOL;
  const TX = 920, TY = 805, ruz = .25 * Math.sin(t * 1.4) + 1.1 * Math.sin(Math.PI * sv);
  R.havuz(lerp(960, TX, k), lerp(520, 560, k), lerp(980, 430, k), { kar: lerp(.45, .78, k), isi: lerp(.12, .3, k), renk: '255,214,160', parla: { x: 380, y: 140, r: 120, a: .22 * k } });
  R.kenarIsik({ katlar: [4], d: 4, r: 900, a: lerp(.4, 1, k), x: 300, y: 200 });
  // arka: tiyatro karanlığı + ikinci perde (dalgalanır)
  R.kat(0, .6, 0); R.ton(P.rect(-800, -600, 3600, 2400), .1, 1, { kenar: false });
  const pdx = Math.sin(t * .9) * 10, arka = P.rect(300, 110, 1320, 700); R.ton(arka, .42, 1, { kw: 3 });
  for (let i = 0; i < 22; i++) { const x = 330 + i * 60; R.cizgi(P.sp([[x, 116], [x + pdx * Math.sin(i), 460], [x - pdx * .6, 800]], false, .8), 3, .32, .6); }
  // gölge: ışık soldan, gölge arka perdede sağa düşer; `Taklit`te insan gölgesi çöker, ayı gölgesi yükselir (dört ayak)
  { R.kat(1, .6, 0); R.klipYol(arka); const gx = TX + 250, gy = TY - 30, th = KISI.yap({ cins: 'k', yas: .3, donem: '532', sac: 'topuz', imza: 'manto', x: TX, y: TY, boy: 400, f: 1, ruzgar: ruz });
    const sh = 1 - tk; if (sh > 0) { const m = new DOMMatrix([1.35, 0, -.08, 1.35 * sh, gx - TX * 1.35 + .08 * TY, gy - TY * 1.35 * sh]); C_dol(R, [...th.koyu.l, ...th.vurgu.l].map(p => C_mat(p, m)), 'rgba(22,14,8,.62)', 3); }
    if (tk > 0) { const ay = C_ayi(gx - 20, gy, 360, 1, tk >= 1 ? fT(t) * .5 : 0), m = new DOMMatrix([1, 0, 0, tk, 0, gy - gy * tk]); C_dol(R, ay.map(p => C_mat(p, m)), 'rgba(22,14,8,.62)', 3); }
    R.klipBitir(); }
  // döşeme ve rampa
  R.kat(2, .8, .6); R.ton(P.rect(-800, 800, 3600, 600), .44, 1, { kw: 4 }); for (let i = 0; i < 4; i++) R.cizgi(P.poly([[-800, 812 + i * 22], [2800, 812 + i * 22]], false), 2, .32, .6);
  // kardeşler (arka kademede, perde gölgesinde) ve Theodora
  R.kat(3, .85, .7); C_kiz(R, { x: 520, y: 776, boy: 330, f: 1, yas: .36, ruzgar: .1 * Math.sin(t * 1.2) }, 1); C_kiz(R, { x: 700, y: 768, boy: 300, f: -1, yas: .24, ruzgar: .1 * Math.sin(t * 1.5 + 2) }, 1);
  R.kat(4, .85, .8); temasGolge(R, TX, TY + 2, 40, 6); const egl = Math.sin(Math.PI * clamp((fT(t) - E_(st, 'gulduruyor')) / .9));   // Neon v1: `güldürüyor`da eğilip doğrulur (kollar manto altında)
  C_kiz(R, { x: TX, y: TY, boy: 400, f: 1, yas: .3, egim: .4 * egl + .5 * Math.sin(Math.PI * sv), ruzgar: ruz + .9 * egl, basEgim: .04 * Math.sin(t * 1.1) - .08 * Math.sin(Math.PI * sv) }, 1, true);
  // ön perde: iki kanat, `komedyen`de açılır
  R.kat(5, .9, .8); const w = lerp(330, 150, k);
  for (const [x0, sg] of [[300, 1], [1620, -1]]) { const sw = Math.sin(t * 1.1 + x0) * 8, xi = x0 + sg * w; R.ton(P.sp([[x0 - sg * 40, 60], [xi, 60], [xi + sw, 420], [xi - sg * 20 + sw * 1.5, 820], [x0 - sg * 40, 820]], true, .5), .3, 1, { kw: 3 });
    for (let i = 1; i < 5; i++) R.cizgi(P.sp([[x0 + sg * w * i / 5, 66], [x0 + sg * w * i / 5 + sw * .7, 450], [x0 + sg * w * i / 5 + sw * 1.2, 812]], false, .8), 3, .2, .6); }
  R.ton(P.rect(260, 40, 1400, 64), .26, 1, { kw: 3 }); for (let i = 0; i < 28; i++) R.ton(P.poly([[270 + i * 50, 104], [295 + i * 50, 132], [320 + i * 50, 104]]), .3, 1, { kenar: false });   // saçak
  // sahne ağzı (koyu çerçeve)
  R.kat(6, 1, .6); R.koyu(P.P(q => { q.rect(-800, -600, 3600, 2400); q.moveTo(250, 30); q.lineTo(250, 860); q.lineTo(1670, 860); q.lineTo(1670, 30); q.closePath(); }), { pay: 4, payA: .3 });
  // seyirci: iki şerit, `güldürüyor`da baş dalgası
  const dal = gu > 0 ? .9 - .25 * clamp((t - E_(st, 'gulduruyor') - 1.4) / 1.2) : .08;   // Neon v1: ritmik baş dalgası (şeridin kendi salınımı), `güldürüyor`dan sonra sürer
  R.kat(7, 1.12, .7); KALABALIK.serit(R, { y: 1000, x0: -300, x1: 2200, s: 22, tohum: 231, t: fT(t), dalga: dal, yj: .5 });
  R.kat(8, 1.25, .8); KALABALIK.serit(R, { y: 1110, x0: -300, x1: 2200, s: 32, tohum: 232, t: fT(t) + .4, dalga: dal * .9, yj: .4 });
}, { komedyen: [560, 60, 800, 760], taklit: [1050, 150, 520, 660], gulduruyor: [0, 880, 1920, 200] },
  [[0, { x: 900, y: 540, z: 1 }], ['@taklit', { x: 960, y: 535, z: 1.01 }], [1, { x: 1030, y: 530, z: 1.02 }]]);

// P024 (87,16; 3,94 sn) orta, gündüz: sahne binasının arka girişi (perde saçaklı açıklık, kanat yok), yırtık afişler; Theodora açıklıktan çıkıp yürür (takip); karşıdan iki saygın kadın.
// `sahne` açıklığın üstündeki afiş güneşte ışık alır (sol üst); `kötü` iki kadın yürürken ayrılır, aralarındaki boşluk açılır, başlar kalkar (sağ); `demek` yandaki yırtık afiş kayıp düşer (sol alt). Cinsel ima, gece, fener, sokak kodu yok.
pf('P024', (R, st) => { const t = st.t, lt = fT(t) - st.at, sa = ey(st, 'sahne', .4), kt = ey(st, 'kotu', .7, E.io2), dm = ey(st, 'demek', .6, E.in2), P = YOL;
  R.havuz(900, 260, 1500, { kar: .22, isi: .2, renk: '255,226,176' }); R.kenarIsik({ katlar: [3, 4], d: 3, r: 1600, a: .7, x: 300, y: -200 });
  // gök ve uzak yapılar (sağ, solmuş)
  R.kat(0, .35, 0); R.tonGrad(P.rect(-800, -600, 3600, 1400), .74, .86, -200, 700);
  { const r = rng(14); R.ton(P.P(q => { q.moveTo(900, 760); let x = 900; while (x < 2800) { const w = 90 + r() * 140, h = 140 + r() * 200; q.lineTo(x, 760 - h); if (r() < .6) q.lineTo(x + w / 2, 760 - h - w * .22); q.lineTo(x + w, 760 - h); x += w; } q.lineTo(2800, 760); q.closePath(); }), .58, 1, { kw: 3 }); }
  R.sis(.35, '226,212,184');
  // sokak
  R.kat(1, .8, 0); R.ton(P.rect(-800, 740, 3600, 800), .66, 1, { kw: 4 }); { const r = rng(5); for (let i = 0; i < 36; i++) { const y = 760 + r() * 300, x = -400 + r() * 2600; R.cizgi(P.poly([[x, y], [x + 60 + r() * 90, y + 1]], false), 2, .56, .45); } }
  // bina duvarı: taş sıraları, açıklık (kapı kanadı yok), saçaklı perde, afişler
  R.kat(2, .9, .7); const duvar = P.rect(-900, -100, 2080, 880); R.ton(duvar, .54, 1, { kw: 5 });
  for (let j = 0; j < 14; j++) for (let i = 0; i < 12; i++) { const x = -900 + i * 180 + (j % 2) * 90, y = -100 + j * 64; R.cizgi(P.poly([[x, y], [x + 176, y], [x + 176, y + 62]], false), 2, .44, .45); }
  const acik = P.rect(470, 330, 300, 450); R.ton(acik, .12, 1, { kw: 3 }); R.ton(P.sp([[480, 336], [560, 336], [540, 560], [500, 780], [480, 780]], true, .6), .2, 1, { kenar: false });   // içte toplanmış koyu perde
  const sw = Math.sin(t * 1.6) * 3; R.ton(P.rect(450, 300, 340, 44), .4, 1, { kw: 3 }); for (let i = 0; i < 17; i++) R.ton(P.poly([[452 + i * 20, 344], [462 + i * 20 + sw, 372], [472 + i * 20, 344]]), .4, 1, { kenar: false });   // perde saçağı (sallanır)
  R.ton(C_yirtik(620, 200, 250, 120, 3), lerp(.8, .94, sa), 1, { kw: 3 }); for (let i = 0; i < 3; i++) R.cizgi(P.sp([[530, 175 + i * 26], [600, 168 + i * 26], [700, 180 + i * 26]], false, .8), 5, .45, .4);
  if (sa > 0) R.isik(620, 200, 220, .45 * sa);
  { const dy = 820 * dm, rot = .9 * dm, cx = 290, cy = 560 + dy; R.kat(3, 1, .6 * (dm > 0 ? 1 : .5)); const m = new DOMMatrix().translate(cx, cy).rotate(rot * 57.3).translate(-290, -560);
    R.ton(C_mat(C_yirtik(290, 560, 170, 210, 11), m), .86, 1, { kw: 3 }); R.cizgi(C_mat(P.sp([[230, 520], [290, 510], [340, 540]], false, .8), m), 5, .45, .4); }   // yırtık afiş kayıp düşer
  // Theodora açıklıktan çıkıp sağa yürür (ayak etek içinde); kurdele
  const TS = 640, faz = lt * .9, tx = 600 + 75 * lt;
  R.kat(4, 1, .8); C_kiz(R, { x: tx, y: 905, boy: TS, f: 1, yas: .3, poz: 'yuru', faz, go: 1, ruzgar: .2 * Math.sin(t * 2) }, 1, true);
  // iki saygın kadın: karşıdan, yan yana; `kötü`de ayrılır (biri yolun dışına, biri öne), başlar kalkar
  R.kat(5, 1, .8); const kz = E_(st, 'kotu') - st.at, wf = lt * .85, wx = 1840 - 95 * Math.min(lt, kz) + 120 * Math.max(0, lt - kz - .35), wfy = kt > .5 ? 1 : -1;   // Neon v1: `kötü`de sırt dönüp uzaklaşırlar
  for (const [i, dy0, boy, yas] of [[0, -36, 540, .62], [1, 26, 620, .5]]) { const y = 905 + dy0 + (i ? 1 : -1) * 60 * kt, x = wx + (i ? -70 : 110) + (i ? -1 : 1) * 110 * kt, b2 = boy * (1 + (i ? .05 : -.06) * kt);
    temasGolge(R, x, y + 2, b2 * .08, 8); R.kisi({ cins: 'k', yas, donem: '532', sac: 'topuz', x, y, boy: b2, f: wfy, poz: 'yuru', faz: wf + i * .37, go: 1, basEgim: -.1 * kt + .02 * Math.sin(t * 2 + i), golge: false }); }
}, { sahne: [480, 120, 300, 170], kotu: [1150, 500, 600, 500], demek: [160, 420, 280, 600] },
  [[0, { x: 900, y: 540, z: 1.0 }], [1, { x: 1060, y: 545, z: 1.04 }, E.lin]]);

// P025 (91,10; 5,46 sn) ayrıntı: gizli kodeks (koyu, iple bağlı, lekeli) açık masada, yandan mum ışığı. `kitapta` kapak aralanır, içte belge zemini ve kesikler (sağ yarı);
// `kitabı` kapak kapanır; `yayımlamayacak` ip kendiliğinden düğümlenir (sol kenar). Kayıt katmanı yok (nesnenin kendisi).
pf('P025', (R, st) => { const t = st.t, ac = ey(st, 'kitapta', .6, E.out3), kp = ey(st, 'kitabi', .45, E.in2), dg = ey(st, 'yayimlamayacak', .45), P = YOL;
  const u = ac * (1 - kp), fl = Math.sin(t * 11) * .5 + Math.sin(t * 6.3) * .5;
  R.havuz(1500, 420, 1150, { kar: .62, isi: .3, renk: '255,204,140', parla: { x: 1560, y: 330, r: 90, a: .55 + .08 * fl } }); R.kenarIsik({ katlar: [3, 4], d: 4, r: 1300, a: .9, x: 1560, y: 330 });
  R.kat(0, .6, 0); R.ton(P.rect(-800, -600, 3600, 2400), .46, 1, { kenar: false }); for (let i = 0; i < 14; i++) R.cizgi(P.sp([[-800, i * 110 - 200], [500, i * 110 - 186], [1600, i * 110 - 206], [2800, i * 110 - 192]], false, .7), 3, .38, .5);   // masa damarı
  // kodeks: alt blok (sayfa kalınlığı) + içteki sayfa (açılınca) + kapak (sırttan döner) + ip
  const x0 = 640, y0 = 300, w = 640, h = 460;
  R.kat(2, .9, .9); R.ton(P.poly([[x0 - 6, y0 + 10], [x0 + w + 6, y0 + 14], [x0 + w + 10, y0 + h + 40], [x0 - 4, y0 + h + 38]]), .2, 1, { kw: 3 });   // blok kenarı
  for (let i = 0; i < 6; i++) R.cizgi(P.poly([[x0 + w + 4, y0 + 30 + i * 6], [x0 + w + 8, y0 + h + 30 - i * 2]], false), 1.6, .5, .5);
  if (u > 0) { R.kat(3, .9, .6); const sp = P.rect(x0 + 10, y0 + 8, w - 16, h - 6); R.klipYol(sp); SAYFA.zemin(R, x0, y0, w, h, 1, { tohum: 31 }); R.klipBitir();
    R.koyu(KISI.yap({ cins: 'k', yas: .3, donem: '532', sac: 'topuz', imza: 'manto', x: x0 + 440, y: y0 + 376, boy: 250, f: 1 }).koyu, { pay: 3, payA: .5 });   // kesik: küçük kadın silueti (sayfaya yapıştırılmış)
    R.koyu(P.rect(x0 + 300, y0 + 380, 280, 16), { pay: 3, payA: .5 }); for (let i = 0; i < 9; i++) R.koyu(P.ell(x0 + 316 + i * 31, y0 + 398, 12, 10), { pay: 0 });   // kesik: perde saçağı (yuvarlak püsküller; diş okunmasın)
    SAYFA.satir(R, x0 + 300, y0 + 90, 260, clamp((t - E_(st, 'kitapta')) / 1.6) * (1 - kp), .18); }
  R.kat(4, 1, .9); const cw = w * (1 - .62 * u), lift = 34 * u, kap = P.poly([[x0, y0], [x0 + cw, y0 - lift], [x0 + cw + 8 * u, y0 + h - lift * .4], [x0, y0 + h]]);
  R.ton(kap, lerp(.08, .14, u), 1, { kw: 4 }); { const r = rng(8); for (let i = 0; i < 8; i++) R.ton(P.ell(x0 + 60 + r() * (cw - 100), y0 + 40 + r() * (h - 80), 14 + r() * 30, 10 + r() * 22, r()), .07, .7, { kenar: false }); }   // leke
  if (u > .02) R.ton(P.poly([[x0 + cw - 10, y0 - lift + 4], [x0 + cw + 8 * u, y0 - lift], [x0 + cw + 8 * u, y0 + h - lift * .4], [x0 + cw - 10, y0 + h - lift * .4]]), .34, 1, { kenar: false });   // kalkan kapağın kenarı
  for (let i = 0; i < 6; i++) { const yy = y0 + 40 + i * 76; R.ton(P.ell(x0 + 16, yy, 6, 6), .02, 1, { kenar: false }); R.cizgi(P.poly([[x0 + 16, yy], [x0 + 4, yy + 26]], false), 4, .62, .9); }   // sırt dikişi: eğik ilmekler (ayrı şerit yok: iple kesişip haç kurmasın)
  // ip: kapağı ortadan saran yatay bant (kapak aralanınca gevşer), solda iki uç; `yayımlamayacak`ta uçlar düğüme çekilir
  { const gv = u * 36, iy = y0 + h * .44; R.cizgi(P.sp([[x0 - 30, iy], [x0 + cw * .5, iy + 40 + gv], [x0 + cw + 6, iy + 86 - lift * .6 + gv * .4]], false, .8), 7, .64, .95);   // ip eğik (sırt dikişiyle dik kesişmez)
    const d = dg, sl = Math.sin(t * 1.4) * 6 * (1 - d);
    R.cizgi(P.sp([[x0 - 30, iy], [x0 - 70 - 40 * (1 - d), iy + 60 - 30 * d + sl], [x0 - 60 - 90 * (1 - d), iy + 150 - 80 * d + sl * 1.5]], false, .8), 6, .64, .95);
    R.cizgi(P.sp([[x0 - 30, iy], [x0 - 90 + 30 * d, iy - 40 + 10 * d - sl], [x0 - 150 + 70 * d, iy - 20 + 40 * d - sl]], false, .8), 6, .64, .95);
    R.ton(P.ell(x0 - 34, iy, 10 + 10 * d, 8 + 7 * d, .3), .58 + .06 * d, 1, { kw: 2 }); }
  // mum (sağda): gövde + yuvarlak dilli alev (ikinci sıcak ton)
  R.kat(5, 1.05, .8); R.ton(P.rect(1540, 360, 44, 320), .84, 1, { kw: 3 }); R.ton(P.ell(1562, 680, 70, 16), .3, 1, { kw: 3 });
  R.ates(P.sp([[1544, 356], [1546 + 2 * fl, 326], [1562 + 3 * fl, 306], [1578 + 2 * fl, 326], [1580, 356]], true, 1), .8, { kutu: [1540, 300, 44, 60] });   // yuvarlak dilli alev (sivri dil yok)
}, { kitapta: [960, 260, 360, 520], kitabi: [[960, 260, 360, 520], '3.103'], yayimlamayacak: [500, 380, 220, 300] },   // `kitabı` elle: pf'nin ilk 4 harf eşlemesi 'kita' ile `kitapta`yı buluyordu (film.json rel 3,103)
  [[0, { x: 940, y: 540, z: 1.0 }], ['@kitapta', { x: 960, y: 530, z: 1.05 }, E.out3], [1, { x: 950, y: 535, z: 1.1 }]]);

// polyline boyunca yay uzunluğuna göre nokta (u 0..1) ve o noktaya kadarki parça
function C_yolNokta(pts, u) { const L = [0]; for (let i = 1; i < pts.length; i++) L.push(L[i - 1] + Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]));
  const d = clamp(u) * L[L.length - 1]; let i = 1; while (i < pts.length - 1 && L[i] < d) i++; const k = (d - L[i - 1]) / Math.max(1e-6, L[i] - L[i - 1]);
  const p = [lerp(pts[i - 1][0], pts[i][0], k), lerp(pts[i - 1][1], pts[i][1], k)]; return { p, parca: [...pts.slice(0, i), p], yon: Math.atan2(pts[i][1] - pts[i - 1][1], pts[i][0] - pts[i - 1][0]) }; }
// kesik çizgi (yol izi; mürekkep)
function C_kesik(R, pts, w = 4, v = .2, a = .9, dash = [16, 12]) { if (pts.length < 2) return; R.ton(YOL.rect(0, 0, 1, 1), .5, 0); const g = R.g(); g.save(); g.globalAlpha = a; g.strokeStyle = R.renk(v); g.lineWidth = w; g.lineCap = 'round'; g.setLineDash(dash); g.stroke(YOL.sp(pts, false, .5)); g.restore(); }

// P026 (96,56; 4,75 sn) geniş, [K: Gizli] Prokopios'a göre: kodeks sayfasında harita (yazı yok), kâğıt kesiği gemi ve kısa mantolu küçük figür, dalgalar baştan kıpırdar.
// `genç` figür ışık alır (başkentte, sağ üst); `valinin` gemi figürle kıyıdan ayrılır, harita üstünde kayar (~1,05 sn; orta); `Libya'ya` burun Libya kıyısına değer, kıyı ışık alır (sol alt)
const C_ROTA1 = [[1432, 86], [1270, 102], [1110, 134], [1068, 250], [1010, 420], [870, 530], [740, 600], [640, 700], [590, 770]];
pf('P026', (R, st) => { const t = st.t, g = ey(st, 'genc', .4), l = ey(st, 'libyaya', .5), v0 = clamp((st.t - st.at) / Math.max(.5, E_(st, 'valinin') - st.at)), v = .18 * E.out2(v0) + .82 * ey(st, 'valinin', 1.05, E.io2);   /* merkez (Neon v4): gemi ilk kareden yavaşça kıpırdar, `valinin`de hızlanır */
  R.havuz(1000, 430, 1500, { kar: .32, isi: .12, renk: '255,226,180' });
  C_HAR.ciz(R, t, { isikKiyi: l });
  const { p: [sx, sy] } = C_yolNokta(C_ROTA1, v);
  if (v > 0) { R.kat(3, 1, 0); C_kesik(R, C_yolNokta(C_ROTA1, v).parca, 3, .3, .55, [8, 10]); }   // geminin arkasında silik iz
  R.kat(4, 1, .7); G_gemi(R, sx, sy, 22, t, { f: -1, pay: 2, yelken: 1, su: false })   /* gemi birleştirmesi: tek çizim G_gemi */;
  // figür pruvada (seren orada yüksekte; kıçta alçak serenin altında durması darağacı okutur)
  R.kat(6, 1, .6); C_HAR.etiket(R, 'Konstantinopolis', 1700, 40, 50); C_HAR.etiket(R, 'Libya', 430, 720, 50);   // Neon v1: yer adları
  const fx = sx - 41, fy = sy - 12; R.kat(5, 1, .7); C_kiz(R, { x: fx, y: fy, boy: 60, f: -1, yas: .3, pay: 2 }, 1, true); if (g > 0) R.isik(fx, fy - 30, 110, .5 * g * (1 - .6 * v));
  R.kenarIsik({ katlar: [4, 5], d: 2.5, r: 260, a: .95 * g, x: fx + 100, y: fy - 140 });
  C_kayit(R, t);
}, { genc: [1380, -10, 140, 110], valinin: [800, 80, 700, 560], libyaya: [380, 740, 380, 180] },
  [[0, { x: 1080, y: 420, z: .98 }], ['@valinin', { x: 1020, y: 440, z: .96 }, E.out3], [1, { x: 930, y: 500, z: 1.0 }]]);

// P027 (101,31; 3,39 sn) orta, [K: Gizli]: sayfada Libya kıyısı; vali ve Theodora; dalgalar kıpırdar. `ediyorlar` iki figürün kâğıdı ayrı yönlere kayar, araya yırtık girer (orta);
// `yolda` vali gemiye geçer, gemi kıyıdan uzaklaşır; Theodora kumda tek kalır (sağ)
const C_DALGA2 = (() => { const r = rng(83), o = []; for (let i = 0; i < 46; i++) o.push([-300 + r() * 2500, -200 + r() * 860, r()]); return o; })();
pf('P027', (R, st) => { const t = st.t, e = ey(st, 'ediyorlar', .5, E.out3), yo = ey(st, 'yolda', 1.05, E.io2), P = YOL;
  R.havuz(980, 520, 1300, { kar: .3, isi: .14, renk: '255,226,180' }); R.kenarIsik({ katlar: [4, 5], d: 3, r: 1500, a: .7, x: 300, y: -100 });
  R.kat(0, 1, 0); SAYFA.zemin(R, -600, -500, 3200, 2100, 1, { tohum: 17 });
  R.kat(1, 1, 0); for (const [x, y, ph] of C_DALGA2) { if (y > 690) continue; const dx = Math.sin(t * 1.3 + ph * 9) * 8; R.cizgi(P.sp([[x + dx - 34, y], [x + dx - 12, y - 9], [x + dx + 10, y], [x + dx + 32, y - 9]], false, .8), 3, .5, .55); }
  const kiyi = [[-700, 742], [200, 724], [600, 752], [900, 734], [1300, 760], [1700, 726], [2700, 744]];
  R.kat(2, 1, .5); R.ton(P.sp([...kiyi, [2700, 1700], [-700, 1700]], true, .5), .7, 1, { kw: 4 }); R.cizgi(P.sp(kiyi, false, .5), 3, .36, .75);
  { const r = rng(9); for (let i = 0; i < 30; i++) { const x = -300 + r() * 2400, y = 800 + r() * 300; R.cizgi(P.poly([[x, y], [x + 40 + r() * 70, y + 1]], false), 2, .6, .5); } }   // kum
  // yırtık: kara kâğıdında açılan düzensiz çatlak (iki figürün arası)
  if (e > 0) { const r = rng(41), L = [], Rr = [], LB = [], RB = [];   // Neon v1: şimşek/çatlak okunmasın: sayfanın üst kenarından inen kâğıt yırtığı, iki kenarda açık lifli şerit
    for (let y = -640; y <= 1340; y += 22) { const j = (noise1(y / 110, 3) - .5) * 46 + (r() - .5) * 7, w = (12 + r() * 6) * e, b = (7 + r() * 9) * e; L.push([960 + j - w, y]); Rr.push([960 + j + w, y]); LB.push([960 + j - w - b, y]); RB.push([960 + j + w + b, y]); }
    R.kat(3, 1, .7); R.ton(P.poly([...L, ...[...Rr].reverse()]), .18, 1, { kenar: false });
    R.ton(P.poly([...LB, ...[...L].reverse()]), .95, 1, { kenar: false }); R.ton(P.poly([...Rr, ...[...RB].reverse()]), .95, 1, { kenar: false });
    for (let i = 0; i < L.length; i += 2) { const q = r(); R.cizgi(P.poly([LB[i], [LB[i][0] - 6 - 10 * q, LB[i][1] + 5]], false), 1.4, .97, .8); R.cizgi(P.poly([RB[i], [RB[i][0] + 6 + 10 * r(), RB[i][1] - 4]], false), 1.4, .97, .8); } }
  // gemi (sağda kıyıda); `yolda`da açılır
  const gu = clamp((yo - .32) / .68), gx = 1560 + 520 * E.in2(gu), gy = 716 - 70 * gu, gs = 120 * (1 - .45 * gu);
  R.kat(4, 1, .7); G_gemi(R, gx, gy, gs * .9, t, { f: 1, yelken: .55 + .45 * gu, pay: 3, suV: .62 })   /* gemi birleştirmesi: tek çizim G_gemi */;
  // vali: `ediyorlar`da sağa kayar, sırtını döner; `yolda`da gemiye geçer (küçülür: uzaklaşma)
  const vg = clamp(yo / .32), vx = lerp(1080 + 150 * e, gx + 175 * gs / 100, E.io2(vg)), vy = lerp(965, gy - 48 * gs / 100, E.io2(vg)), vb = lerp(560, 300 * gs / 120, E.io2(vg));
  R.kat(5, 1, .8); R.kisi({ cins: 'e', yas: .55, donem: '532', x: vx, y: vy, boy: vb, f: e > .5 ? 1 : -1, poz: vg > 0 && vg < 1 ? 'yuru' : 'dur', faz: vg * .8, go: Math.sin(vg * Math.PI), golge: false });
  if (vg < .1) temasGolge(R, vx, vy + 2, 44, 7);
  // Theodora: `ediyorlar`da sola kayar, sırtını döner; kumda tek kalır
  R.kat(5, 1, .8); const tx = 840 - 150 * e; temasGolge(R, tx, 967, 44, 7); C_kiz(R, { x: tx, y: 965, boy: 560, f: e > .5 ? -1 : 1, yas: .3, ruzgar: .2 * Math.sin(t * 1.4) }, 1, true);
  C_kayit(R, t);
}, { ediyorlar: [640, 330, 640, 760], yolda: [1150, 300, 770, 640] },
  [[0, { x: 960, y: 560, z: 1.0 }], [1, { x: 990, y: 580, z: 1.06 }]]);

// P028 (104,70; 4,41 sn) geniş, [K: Gizli] (plan sonunda kalkar: P029'da yok): harita; İskenderiye'de alçak, kalın, basamaklı fener kesiği; figür kıyı boyunca yürür, harita akar.
// `üzerinden` fener ışık alır (sol); `dönüyor` kalem ucu yol çizgisini Doğu Akdeniz kıyısı boyunca başkente çeker, kubbesiz başkent silueti belirir (üst)
const C_ROTA2 = [[1640, 1012], [1760, 1000], [1900, 1016]], C_ROTA3 = [[1900, 1016], [2150, 1006], [2275, 900], [2295, 760], [2315, 640], [2350, 550], [2420, 505], [2300, 440], [1950, 440], [1700, 400], [1450, 420], [1300, 380], [1255, 260], [1300, 160], [1420, 100], [1478, 60]];
pf('P028', (R, st) => { const t = st.t, lt = fT(t) - st.at, u = ey(st, 'uzerinden', .25, E.out3), d = E.io2(clamp((lt - 1.0) / 2.5)), dc = ey(st, 'donuyor', .5), P = YOL;   // Neon v1: rota 2,5 sn (1,0 → 3,5), başkent `dönüyor`da
  R.havuz(1700, 620, 1700, { kar: .3, isi: .12, renk: '255,226,180' });
  C_HAR.ciz(R, t);
  R.kat(3, 1, .6); R.koyu({ l: C_HAR.fener(1556, 970, 1.5) }, { pay: 3, payA: .5 });   // fener (Pharos): koyu, ince uzun, yukarı incelen üç kademe; tepesinde ilk kareden yanan ateş
  { const fl = Math.sin(t * 9) * 2, ty = 970 - C_HAR.FENER_TEPE * 1.5 + 2, ab = .3 + .7 * u;
    /* ışık huzmeleri (Neon film v1: küçük boyda minare ya da mum okunuyordu): alevden iki yana ikişer ince, uca doğru açılan kama; biri hafif yukarı, biri hafif aşağı denize;
       yavaşça salınır (dönen fener), `üzerinden`de uzar ve parlar. Kule tepesinden yatay düz çubuk yok (haç okunmasın); kamalar alevin yanından başlar */
    { const g = R.g(); R.ton(P.rect(0, 0, 1, 1), .5, 0);
      for (const [bl, wk, rgb, al] of [[5, 1.9, '250,190,90', .45], [1, 1, '255,206,110', .9]]) { g.save(); g.filter = `blur(${bl}px)`;   /* önce geniş sıcak hale, sonra ince parlak öz (açık haritada okunsun) */
        for (const sg of [-1, 1]) for (const [a0, L0] of [[-.3, 260], [.1, 210]]) { const a = a0 + .05 * Math.sin(t * .9 + sg * 1.3), L = L0 * (.5 + .5 * u), x0 = 1556 + sg * 16, y0 = ty - 12, ex = x0 + sg * Math.cos(a) * L, ey2 = y0 + Math.sin(a) * L, w = (6 + 5 * u) * wk, nx = -Math.sin(a) * w, ny = Math.cos(a) * w;
          const gr = g.createLinearGradient(x0, y0, ex, ey2); gr.addColorStop(0, `rgba(${rgb},${al * ab})`); gr.addColorStop(.7, `rgba(${rgb},${.35 * al * ab})`); gr.addColorStop(1, `rgba(${rgb},0)`); g.fillStyle = gr;
          g.beginPath(); g.moveTo(x0, y0 - 1.5); g.lineTo(ex + nx, ey2 + ny * sg); g.lineTo(ex - nx, ey2 - ny * sg); g.lineTo(x0, y0 + 1.5); g.closePath(); g.fill(); }
        g.restore(); } } R.ates(P.sp([[1542, ty], [1543 + fl, ty - 12], [1552 + fl, ty - 20], [1564 + fl * 1.5, ty - 22], [1572 + fl, ty - 14], [1570, ty]], true, 1.1), .6 + .3 * u, { kutu: [1536, ty - 28, 42, 30], a: 1 });   // Neon v3: yana kıvrılan, yuvarlak dilli alev (sivri koni yok)
    R.isik(1556, ty - 12, 150 + 90 * u, .3 + .3 * u); }
  R.kat(6, 1, .6); C_HAR.etiket(R, 'İskenderiye', 1556, 720, 50); C_HAR.etiket(R, 'Libya', 1010, 935, 50); C_HAR.etiket(R, 'Konstantinopolis', 1700, 40, 54, clamp(lt - .6));
  // figür: kıyı boyunca yürür (yerinde adım; harita kamerayla akar)
  const fu = clamp(lt / 1.0), r3 = C_yolNokta(C_ROTA3, Math.max(0, d - .015)), [fx, fy] = d > 0 ? r3.p : C_yolNokta(C_ROTA2, fu).p;   // Neon v2: figür rota ucuyla ilerler, sonunda başkentte
  R.kat(4, 1, 0); C_kesik(R, [[1600, 1014], ...C_yolNokta(C_ROTA2, fu).parca], 3, .28, .6, [8, 10]);
  if (d > 0) { const r3 = C_yolNokta(C_ROTA3, d); C_kesik(R, r3.parca, 4, .2, .9, [14, 10]); }   // Neon v3: kalem yok; rotanın ucu figürün kendisi
  R.kat(5, 1, .7); C_kiz(R, { x: fx, y: fy, boy: 78, f: 1, yas: .3, poz: 'yuru', faz: lt * 1.4, go: 1, pay: 2 }, 1, true);
  // başkent silueti (kubbesiz): yol başkente varırken yapıştırılır
  { const a = dc; if (a > 0) { R.kat(6, 1, .7); const sc = lerp(1.25, 1, E.out3(a)), m = new DOMMatrix([sc, 0, 0, sc, 1462 * (1 - sc), 44 * (1 - sc)]); R.koyu({ l: C_HAR.baskent(1462, 44, 1.2).map(q => C_mat(q, m)) }, { pay: 3, payA: .5 * a, renk: `rgba(24,19,15,${a})` }); R.isik(1462, 20, 120, .35 * a); } }
  C_kayit(R, t);
}, { uzerinden: [1590, 690, 200, 110], donuyor: [1360, -40, 220, 120] },
  [[0, { x: 1640, y: 820, z: 1.12 }], ['@uzerinden-0.5', { x: 1690, y: 805, z: 1.08 }, E.io2], ['@donuyor', { x: 1745, y: 510, z: .75 }, E.io2], [1, { x: 1730, y: 495, z: .73 }]]);

// P029 (109,11; 5,90 sn) orta, kayıt yok: saray avlusuna açılan oda, ışık şeridi baştan kayar. Theodora solda (kısa manto, kurdele); sağda gölgede Jüstinyen (yas .6, koyu chlamys, yanda yamuk tablion; taç yok: henüz imparator değil).
// `Jüstinyen'le` bir adım öne, ışık şeridine (ad ilk geçtiğinde imza, etiket yok); `tanışıyor` Theodora ona döner (sol); `imparator` arka duvara boş tahtın gölgesi düşer (üst); `yeğeni` tahtın gölgesine yaşlı imparatorun oturan gölgesi oturur
pf('P029', (R, st) => { const t = st.t, j = ey(st, 'justinyenle', .6, E.io2), ta = ey(st, 'tanisiyor', .3), im = ey(st, 'imparator', .45), ye = ey(st, 'yegeni', .5, E.out3), P = YOL;
  const sx = 380 + 26 * Math.sin(t * .35 + 1);   // ışık şeridi yavaş kayar
  R.havuz(lerp(900, 1050, j), 560, lerp(950, 1150, j), { kar: .6, isi: .2, renk: '255,222,170' }); R.kenarIsik({ katlar: [3, 4], d: 4, r: 1300, a: .95, x: 150, y: 380 });
  R.kat(0, .6, 0); BIZANS.oda(R, t, { zy: 900, tohum: 5 });
  // avluya açılan kemerli açıklık (sol): solmuş avlu
  R.kat(1, .7, 0); const ac = P.P(q => { q.moveTo(40, 900); q.lineTo(40, 400); q.arc(185, 400, 145, Math.PI, 0); q.lineTo(330, 900); q.closePath(); });
  R.ton(ac, .9, 1, { kw: 3 }); R.klipYol(ac); R.ton(P.rect(0, 640, 400, 300), .78, 1, { kenar: false }); for (let i = 0; i < 3; i++) R.ton(P.rect(70 + i * 90, 470 + i * 20, 40, 200), .72, 1, { kenar: false }); R.klipBitir(); R.cizgi(ac, 14, .3, 1); R.sis(.2, '226,212,184');
  // ışık şeridi: açıklıktan döşemeye ve arka duvara eğik bant
  C_dol(R, [P.poly([[sx + 40, 300], [sx + 260, 300], [sx + 1150, 1100], [sx + 900, 1100]])], 'rgba(255,236,200,.2)', 10);
  // duvar gölgeleri (yumuşak, ışığın tersine): boş taht, sonra oturan yaşlı imparator (amca)
  if (im > 0) { R.kat(2, .75, 0); const tx = 960, ty = 880, gA = `rgba(26,16,10,${.46 * im})`;
    C_dol(R, [P.rect(tx - 205, ty - 440, 74, 300), P.rect(tx - 215, ty - 452, 94, 18), P.rect(tx - 215, ty - 160, 320, 26), P.rect(tx - 205, ty - 134, 24, 134), P.rect(tx + 70, ty - 134, 24, 134), P.rect(tx + 110, ty - 36, 140, 36)], gA, 3);   // düz tepeli taht + ayak taburesi
    if (ye > 0) { const k = KISI.yap({ cins: 'e', yas: .86, donem: '532', sapka: 'tac532', poz: 'otur', x: tx - 40, y: ty - 6 - 46 * (1 - ye), boy: 560, f: 1 }); C_dol(R, k.koyu.l, `rgba(26,16,10,${.55 * ye})`, 3); } }
  // Jüstinyen: gölgeden ışık şeridine bir adım
  R.kat(3, .9, .8); const aj = ey(st, 'tanisiyor', .7, E.io2), jx = lerp(1440, 1250, j) - 45 * aj;; temasGolge(R, jx, 907, 70, 9); just(R, { x: jx, y: 905, f: -1, sapka: null, poz: (j > 0 && j < 1) || (aj > 0 && aj < 1) ? 'yuru' : 'dur', faz: j * .5 + aj * .5, go: Math.max(Math.sin(j * Math.PI), Math.sin(aj * Math.PI)), boy: 790 * (1 + .005 * Math.sin(t * 1.5)), ruzgar: .25 * Math.sin(t * 1.3), basEgim: .03 * Math.sin(t * .7 + 1) - .12 * im * (1 - .6 * ye) }, j);   // Neon v2: tanışmada o da yarım adım, sürekli nefes ve manto ucu
  { const a = .6 * (1 - j); if (a > .01) { R.kat(5, .9, 0); C_dol(R, [P.rect(1180, 80, 800, 900)], `rgba(12,8,6,${a})`, 40); } }   // gölge örtüsü (adımla çekilir)
  // Theodora: önce açıklığa bakar, `tanışıyor`da ona döner
  const ad = ey(st, 'tanisiyor', .7, E.io2), tx = 640 + 70 * ad;   // Neon v1: dönüp yarım adım ona doğru
  R.kat(4, 1, .85); temasGolge(R, tx, 912, 66, 9); C_kiz(R, { x: tx, y: 910, boy: 760 * (1 + .005 * Math.sin(t * 1.7 + 2)), f: ta > .5 ? 1 : -1, yas: .3, poz: ad > 0 && ad < 1 ? 'yuru' : 'dur', faz: ad * .5, go: Math.sin(ad * Math.PI), basEgim: .03 * Math.sin(t * .8) + .1 * ye, ruzgar: .3 * Math.sin(t * 1.2) }, 1, true);
}, { justinyenle: [1100, 120, 500, 820], tanisiyor: [520, 150, 260, 300], imparator: [740, 420, 520, 460], yegeni: [760, 480, 420, 400] },
  [[0, { x: 960, y: 545, z: 1.0 }], ['@justinyenle', { x: 980, y: 540, z: 1.02 }, E.out3], ['@imparator', { x: 975, y: 530, z: 1.045 }], [1, { x: 970, y: 525, z: 1.07 }]]);
