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
  q.push(P.sp([[X(.4), Y(.7)], [X(.56), Y(.76)], [X(.72), Y(.7)], [X(.92), Y(.6)], [X(.94), Y(.52)], [X(.74), Y(.48)], [X(.5), Y(.5)]], true, .8));   // baş + burun
  q.push(P.ell(X(.6), Y(.79), .055 * s, .05 * s));   // kulak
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
    [2255, 880], [2270, 760], [2290, 640], [2320, 540], [2380, 490], [2440, 470], [2330, 462], [2150, 478], [1950, 468], [1780, 430], [1690, 445], [1560, 480], [1400, 470], [1270, 462], [1230, 410], [1250, 340], [1200, 270], [1170, 200], [1130, 160], [1250, 135], [1390, 112], [1462, 74], [1488, 42],
    [1600, -10], [1900, -40], [3600, -60], [3600, 1600]], true, .35);
  const avrupa = P.sp([[-700, -700], [3600, -700], [3600, -150], [1700, -130], [1560, -90], [1494, 4], [1458, 30], [1380, 52], [1250, 84], [1150, 108], [1085, 124], [1000, 114], [880, 130], [760, 150], [700, 175], [720, 250], [745, 300], [725, 340], [650, 330], [600, 362], [560, 420], [500, 452], [440, 420], [410, 360], [380, 270], [330, 180],
    [250, 120], [120, 90], [40, 130], [-20, 160], [-80, 230], [-160, 320], [-250, 370], [-330, 330], [-300, 250], [-400, 120], [-700, 0]], true, .35);
  const adalar = [P.ell(900, 600, 150, 22, -.05), P.ell(2020, 620, 78, 22, -.15), P.ell(1385, 512, 20, 11, .3), P.ell(1180, 300, 22, 12, .5), P.ell(1120, 230, 16, 10, 0)];
  const ctx = makeCanvas(4, 4).getContext('2d'), deniz = (x, y) => !ctx.isPointInPath(asya, x, y) && !ctx.isPointInPath(avrupa, x, y) && !adalar.some(a => ctx.isPointInPath(a, x, y));
  const dalgalar = []; { const r = rng(61); for (let i = 0; i < 400 && dalgalar.length < 120; i++) { const x = -300 + r() * 3000, y = -100 + r() * 1150; if (deniz(x, y) && deniz(x + 40, y) && deniz(x - 10, y)) dalgalar.push([x, y, r()]); } }
  // zemin: belge kâğıdı (deniz) + kara (açık ton kesik) + kıyı çizgisi + dalga kesikleri (baştan kıpırdar)
  function ciz(R, t, o = {}) {
    R.kat(0, 1, 0); SAYFA.zemin(R, -400, -500, 3700, 1950, 1, { tohum: 9 });
    R.kat(1, 1, .5); for (const L of [asya, avrupa, ...adalar]) R.ton(L, .7, 1, { kw: 4 });
    for (const L of [asya, avrupa, ...adalar]) R.cizgi(L, 3, .36, .75);
    R.kat(2, 1, 0); for (const [x, y, ph] of dalgalar) { const dx = Math.sin(t * 1.3 + ph * 9) * 6; R.cizgi(P.sp([[x + dx - 22, y], [x + dx - 8, y - 6], [x + dx + 6, y], [x + dx + 20, y - 6]], false, .8), 2.2, .5, .55); }
    if (o.isikKiyi) { const g = o.isikKiyi; R.kat(2, 1, 0); R.cizgi(P.sp([[330, 1010], [380, 930], [440, 850], [520, 805], [620, 815], [700, 860]], false, .6), 9, .95, .85 * g); R.isik(520, 830, 160, .5 * g); }
  }
  // Konstantinopolis silueti: kubbesiz, düz ve kırma çatılar, alçak sur (küçük)
  function baskent(R, x, y, s = 1) { const q = [], r = rng(4); let xx = x - 52 * s; while (xx < x + 52 * s) { const w = (10 + r() * 12) * s, h = (10 + r() * 18) * s; q.push(r() < .5 ? P.poly([[xx, y], [xx, y - h], [xx + w / 2, y - h - w * .3], [xx + w, y - h], [xx + w, y]]) : P.rect(xx, y - h, w, h)); xx += w + 2 * s; }
    q.push(P.rect(x - 56 * s, y - 6 * s, 112 * s, 8 * s)); return q; }
  // İskenderiye feneri (Pharos): alçak, kalın, üç basamak (ince kule ya da minare okunmasın: Ön sınama 1)
  function fener(x, y, s = 1) { return [P.rect(x - 36 * s, y - 24 * s, 72 * s, 24 * s), P.rect(x - 26 * s, y - 44 * s, 52 * s, 21 * s), P.rect(x - 17 * s, y - 60 * s, 34 * s, 17 * s)]; }
  return { ciz, baskent, fener, deniz };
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
  R.havuz(lerp(960, TX, k), lerp(520, 560, k), lerp(980, 430, k), { kar: lerp(.45, .78, k), isi: lerp(.12, .3, k), renk: '255,214,160', parla: { x: 380, y: 140, r: 140, a: .35 * k } });
  R.kenarIsik({ katlar: [4], d: 4, r: 900, a: lerp(.4, 1, k), x: 300, y: 200 });
  // arka: tiyatro karanlığı + ikinci perde (dalgalanır)
  R.kat(0, .6, 0); R.ton(P.rect(-800, -600, 3600, 2400), .1, 1, { kenar: false });
  const pdx = Math.sin(t * .9) * 10, arka = P.rect(300, 110, 1320, 700); R.ton(arka, .42, 1, { kw: 3 });
  for (let i = 0; i < 22; i++) { const x = 330 + i * 60; R.cizgi(P.sp([[x, 116], [x + pdx * Math.sin(i), 460], [x - pdx * .6, 800]], false, .8), 3, .32, .6); }
  // gölge: ışık soldan, gölge arka perdede sağa düşer; `Taklit`te insan gölgesi çöker, ayı gölgesi yükselir (dört ayak)
  { R.kat(1, .6, 0); R.klipYol(arka); const gx = TX + 250, gy = TY - 30, th = KISI.yap({ cins: 'k', yas: .3, donem: '532', sac: 'topuz', imza: 'manto', x: TX, y: TY, boy: 400, f: 1, ruzgar: ruz });
    const sh = 1 - tk; if (sh > 0) { const m = new DOMMatrix([1.35, 0, -.08, 1.35 * sh, gx - TX * 1.35 + .08 * TY, gy - TY * 1.35 * sh]); C_dol(R, [...th.koyu.l, ...th.vurgu.l].map(p => C_mat(p, m)), 'rgba(22,14,8,.62)', 3); }
    if (tk > 0) { const ay = C_ayi(gx + 70, gy, 380, 1, tk >= 1 ? fT(t) * .5 : 0), m = new DOMMatrix([1, 0, 0, tk, 0, gy - gy * tk]); C_dol(R, ay.map(p => C_mat(p, m)), 'rgba(22,14,8,.62)', 3); }
    R.klipBitir(); }
  // döşeme ve rampa
  R.kat(2, .8, .6); R.ton(P.rect(-800, 800, 3600, 600), .44, 1, { kw: 4 }); for (let i = 0; i < 4; i++) R.cizgi(P.poly([[-800, 812 + i * 22], [2800, 812 + i * 22]], false), 2, .32, .6);
  // kardeşler (arka kademede, perde gölgesinde) ve Theodora
  R.kat(3, .85, .7); C_kiz(R, { x: 520, y: 776, boy: 330, f: 1, yas: .36, ruzgar: .1 * Math.sin(t * 1.2) }, 1); C_kiz(R, { x: 700, y: 768, boy: 300, f: -1, yas: .24, ruzgar: .1 * Math.sin(t * 1.5 + 2) }, 1);
  R.kat(4, .85, .8); temasGolge(R, TX, TY + 2, 40, 6); C_kiz(R, { x: TX, y: TY, boy: 400, f: 1, yas: .3, ruzgar: ruz, basEgim: .04 * Math.sin(t * 1.1) - .08 * Math.sin(Math.PI * sv) }, 1, true);
  // ön perde: iki kanat, `komedyen`de açılır
  R.kat(5, .9, .8); const w = lerp(330, 150, k);
  for (const [x0, sg] of [[300, 1], [1620, -1]]) { const sw = Math.sin(t * 1.1 + x0) * 8, xi = x0 + sg * w; R.ton(P.sp([[x0 - sg * 40, 60], [xi, 60], [xi + sw, 420], [xi - sg * 20 + sw * 1.5, 820], [x0 - sg * 40, 820]], true, .5), .3, 1, { kw: 3 });
    for (let i = 1; i < 5; i++) R.cizgi(P.sp([[x0 + sg * w * i / 5, 66], [x0 + sg * w * i / 5 + sw * .7, 450], [x0 + sg * w * i / 5 + sw * 1.2, 812]], false, .8), 3, .2, .6); }
  R.ton(P.rect(260, 40, 1400, 64), .26, 1, { kw: 3 }); for (let i = 0; i < 28; i++) R.ton(P.poly([[270 + i * 50, 104], [295 + i * 50, 132], [320 + i * 50, 104]]), .3, 1, { kenar: false });   // saçak
  // sahne ağzı (koyu çerçeve)
  R.kat(6, 1, .6); R.koyu(P.P(q => { q.rect(-800, -600, 3600, 2400); q.moveTo(250, 30); q.lineTo(250, 860); q.lineTo(1670, 860); q.lineTo(1670, 30); q.closePath(); }), { pay: 4, payA: .3 });
  // seyirci: iki şerit, `güldürüyor`da baş dalgası
  const dal = Math.sin(Math.PI * gu) * .9;
  R.kat(7, 1.12, .7); KALABALIK.serit(R, { y: 1000, x0: -300, x1: 2200, s: 22, tohum: 231, t: fT(t), dalga: dal, yj: .5 });
  R.kat(8, 1.25, .8); KALABALIK.serit(R, { y: 1110, x0: -300, x1: 2200, s: 32, tohum: 232, t: fT(t) + .4, dalga: dal * .9, yj: .4 });
}, { komedyen: [560, 60, 800, 760], taklit: [1050, 150, 520, 660], gulduruyor: [0, 880, 1920, 200] },
  [[0, { x: 900, y: 540, z: 1 }], ['@taklit', { x: 960, y: 535, z: 1.01 }], [1, { x: 1030, y: 530, z: 1.02 }]]);
