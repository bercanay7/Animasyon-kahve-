// sahne_h.js: H. Hipodrom (P091-P108, film 377,32-454,29 sn). pf() API (ortak.js); süre, ölçek ve çapalar zaman/film.js'ten.
// Bütün üst düzey adlar H_ önekli. D_ (sahne_d.js), E_ (sahne_e.js), F_ (sahne_f.js) yardımcıları doğrudan çağrılır: D_kisi, D_kapi, D_surgu, D_kalkan, D_ust, E_belisarius, E_serit, E_mizrak, E_kemer, E_dol, E_toz, E_flama, F_hypatios, F_hipoSet, F_tribun, F_taht, F_parapet, F_kum, F_duman.
// Sabitler (cekim.md): 1 tempo, 2 VURGU (bu bölümde Theodora yok: karede mor yok), 3 kit (yüz yok, el yok), 4 ölüm dili (yatma + iz, KAGIT.yat; kümede siluet boşluğu, yandan tek figürde taban izi), 7 hassasiyet, 9 Hipodrom.
// Merkez notları: kapı D'nin sürgü diliyle (kasaya bağlı çubuk, uçlarında kelepçe); katliam büyük ölçekte yatma (çok küme, yığın yok, kan ve kırmızı yok); P104 üç dalga;
// H11 kumdan bakar; H11 sonrası 1,2 sn sessizlikte hareket en aza iner ama donmaz; P107 her onuncu figür yatar; P108 dalga ve iki kâğıt parça, beden yok. Ses yayı yok.
'use strict';
const H_P = YOL;
// ── H_ yardımcıları (ortak dosyaya öneri: raporda) ──
// plan aralığındaki bir sözcüğün zamanı (atılan çapalar: eylem kaydına girmez, kamera hareketinin içinde kalır)
const H_soz = (st, w) => { const F = st.F || FILMI[st.id], k = katla(w).slice(0, 4), x = (window.WORDS || []).find(x => x.s >= F.bas - .05 && x.s < F.bas + F.sure && katla(x.w).startsWith(k)); return x ? x.s : st.at + F.sure / 2; };
const H_u = (st, T, d, e = E.out3) => e(clamp((fT(st.t) - T) / d));
// yolları tabana doğru bas (yerde yatan iz ya da düz kâğıt): sy dikey ölçek, sk yana eğim
const H_bas = (paths, by, sy, sk = 0, dx = 0, dy = 0) => paths.map(q => yolMat(q, new DOMMatrix([1, 0, sk, sy, -sk * by + dx, by - by * sy + dy])));
// iz (KAGIT.yat'ın iz diliyle aynı: kalın koyu kontur + zeminden açık dolgu; yalnız birleşik dış hat)
function H_iz(R, paths, A = 1, o = {}) { if (A <= .003) return; const g = R.g(); R.ton(H_P.rect(0, 0, 1, 1), .5, 0); g.save(); g.globalAlpha = A; g.strokeStyle = 'rgb(46,34,24)'; g.lineWidth = o.lw ?? 4; g.lineJoin = 'round';
  for (const q of paths) g.stroke(q); g.fillStyle = R.renk(o.v ?? .82); for (const q of paths) g.fill(q); g.restore(); }
// iz = çöküntü (merkez, 13 Aralık düzeltmesi): kümenin kendi siluet boşluğu, kumdan ~%20 koyu düz dolgu, kontursuz; üst kenarında ince gölge payı (d px).
// Beyaz ya da krem iç yok (beyaz dolgu + koyu kontur küçük boyda bulut ve koyun okunuyordu). v: dolgu tonu, A görünürlük
function H_cukur(R, paths, A = 1, v = .6, d = 3) { if (A <= .003) return; const g = R.g(); R.ton(H_P.rect(0, 0, 1, 1), .5, 0); const P = new Path2D(); for (const q of paths) P.addPath(q);
  g.save(); g.globalAlpha = A; g.strokeStyle = 'rgba(46,34,24,.6)'; g.lineWidth = 2 * Math.max(.8, d * .45); g.lineJoin = 'round'; g.stroke(P); g.fillStyle = R.renk(v - .14); g.fill(P); g.clip(P); g.translate(0, d); g.fillStyle = R.renk(v); g.fill(P); g.restore(); }   /* önce kontur sonra dolgu: yalnız birleşik dış hat kalır (iç daireler çalı okunuyordu) */   /* ince iç kontur: baş ve omuz hattı yakında da seçilsin (Neon: çalı/bulut) */
const H_IZV = .6;   /* kum .74 → iz .60 (~%19 koyu); gölge payı .46 */
// Belisarius (E_belisarius + yerel düzeltme, v2): göz hizasındaki açık miğfer kenar bandı yakın planda "gözü bağlı" okunuyordu.
// Eski bant koyu kâğıtla örtülür; ince açık bant miğfer kubbesinin üst yarısına (alnın üstüne) alınır. sahne_e.js değişmedi.
function H_belisarius(R, o = {}) { const k = E_belisarius(R, o), [bx, by] = k.bas, r = k.boy * .066, f = o.f || 1, isik = o.isik ?? 1;
  const eski = H_P.P(q => { q.moveTo(bx + f * r * 1.08, by - r * .02); q.quadraticCurveTo(bx, by - r * .42, bx - f * r * 1.1, by - r * .08); q.lineTo(bx - f * r * 1.08, by + r * .2); q.quadraticCurveTo(bx, by - r * .08, bx + f * r * 1.06, by + r * .14); q.closePath(); });
  D_ust(R, eski, 'rgb(24,19,15)');
  D_ust(R, H_P.P(q => { q.moveTo(bx + f * r * .9, by - r * .62); q.quadraticCurveTo(bx, by - r * .86, bx - f * r * .92, by - r * .6); q.lineTo(bx - f * r * .9, by - r * .5); q.quadraticCurveTo(bx, by - r * .74, bx + f * r * .88, by - r * .52); q.closePath(); }), R.renk(lerp(.3, .52, isik)));
  return k; }
// muhafız miğferi (D_migfer'in yön alan kopyası: ense siperi başın arkasında; sorguç yok, tüylü miğfer yalnız Belisarius)
function H_migfer(R, x, y, r, f = 1) { const X = u => x + f * u * r, Y = v => y + v * r, pts = [[-1.05, .15], [-1.05, -.1]];
  for (let i = 0; i <= 12; i++) { const a = Math.PI - i / 12 * Math.PI; pts.push([Math.cos(a) * 1.05, -.1 - Math.sin(a) * .9]); }
  pts.push([1.05, .15], [.6, .12], [-.4, .5], [-.9, .45]); R.koyu(H_P.poly(pts.map(([u, v]) => [X(u), Y(v)])), { pay: 3, payA: .6 });
  R.ic(H_P.sp([[X(-.9), Y(-.05)], [X(0), Y(-.12)], [X(.95), Y(-.05)]], false, .8), Math.max(1.4, r * .06)); }
// ikinci komutanın ve birliğinin miğferi: alçak konik (sorguçsuz), alın hattında açık kenar bandı (başın içinde)
function H_konik(R, x, y, r, f = 1, isik = 0) { const X = u => x + f * u * r, Y = v => y + v * r;
  R.koyu(H_P.P(q => { q.moveTo(X(-1.1), Y(.28)); q.lineTo(X(-1.06), Y(-.05)); q.quadraticCurveTo(X(-.82), Y(-.95), X(-.06), Y(-1.5)); q.quadraticCurveTo(X(.78), Y(-.95), X(1.06), Y(-.05)); q.lineTo(X(1.02), Y(.12)); q.lineTo(X(.55), Y(.1)); q.lineTo(X(-.5), Y(.45)); q.lineTo(X(-1.0), Y(.44)); q.closePath(); }), { pay: 3, payA: .6 });
  D_ust(R, H_P.poly([[X(-1.04), Y(-.08)], [X(1.04), Y(-.08)], [X(1.0), Y(.06)], [X(-1.0), Y(.06)]]), R.renk(lerp(.32, .58, isik))); }
// asker (muhafız, birlik, Hypatios'un adamları): siluet + miğfer ('kubbe' | 'konik' | false) + isteğe bağlı mızrak (gövdenin önünde yerden eğik; el yok) ve göğüs hizasında düz yüzlü kalkan
function H_asker(R, o) { const S = o.boy, f = o.f || 1, k = D_kisi(R, { ...E_ER, yas: o.yas ?? .45, sapka: null, ...o }, { renk: o.renk, payA: o.payA });
  const [bx, by] = k.bas;
  if (o.mig === 'konik') H_konik(R, bx, by - S * .02, S * .068, f, o.isik || 0); else if (o.mig !== false) H_migfer(R, bx, by - S * .025, S * .072, f);
  if (o.mizrak != null) E_mizrak(R, o.x + f * S * .15, o.y + 2, S * (o.mL ?? 1.3), o.mizrak, { w: Math.max(2.5, S * .009) });
  if (o.kalkan) H_kalkan(R, bx + f * S * .07, k.omuz[1] + S * .15, S * .105);
  return k; }
// düz burma bant (F_hypatios'un bantDuz biçimi): merkez (cx, cy), r baş yarıçapı, a görünürlük, rt dönme (düşerken)
function H_bant(R, cx, cy, r, a = 1, rt = 0) { const w = r * 1.5, h = r * .3, c = Math.cos(rt), s = Math.sin(rt), T = ([u, v]) => [cx + u * c - v * s, cy + u * s + v * c];
  F_okre(R, H_P.sp([[-w / 2, -h / 2], [w / 2, -h / 2], [w / 2 + h * .3, 0], [w / 2, h / 2], [-w / 2, h / 2], [-w / 2 - h * .3, 0]].map(T), true, .4), a);
  for (let i = 0; i < 7; i++) { const [x, y] = T([-w * .42 + i * w * .14, 0]); F_ust(R, H_P.ell(x, y, h * .34, h * .14, .9 + rt), 'rgb(116,88,46)', a * .9); } }
// delik kemer (dış dikdörtgenin içinde ters yönlü alt yol: nonzero dolguda delik kalır)
function H_kemerDelik(q, x, yb, w, ust) { q.moveTo(x, yb); q.lineTo(x + w, yb); q.lineTo(x + w, ust + w / 2); q.arc(x + w / 2, ust + w / 2, w / 2, 0, Math.PI, true); q.closePath(); }
// düz yüzlü yuvarlak kalkan (D_kalkan'ın parıltısız hâli: beyaz leke odak çalıyordu; küçük, sönük parıltı)
function H_kalkan(R, x, y, r) { R.koyu(H_P.ell(x, y, r, r), { payA: .6 }); D_ust(R, H_P.ell(x, y, r * .9, r * .9), R.renk(.17)); D_ust(R, H_P.ell(x - r * .34, y - r * .36, r * .3, r * .12, -.7), R.renk(.3), .7); }   /* v2: içi koyu dolu disk, göbek yok (boş halka + nokta gözlük/tekerlek okunuyordu) */
// ince mızrak (v3: P102/P103 kalabalığı üstünde; E_mizrak'ın geniş yaprak ucu büyük ölçekte damla okunuyordu): dar, uzun uç
function H_mizrak(R, x, y, L, a, o = {}) { const sx = Math.sin(a), cx = Math.cos(a), w = o.w ?? 3, uL = o.uL ?? Math.min(46, L * .07), uw = o.uw ?? Math.max(w * 1.6, 5), tx = x + sx * (L - uL), ty = y - cx * (L - uL), px = cx, py = sx;
  R.koyu({ l: [H_P.poly([[x - px * w, y - py * w], [x + px * w, y + py * w], [tx + px * w, ty + py * w], [tx - px * w, ty - py * w]]), H_P.poly([[tx - px * uw, ty - py * uw], [tx + sx * uL, ty - cx * uL], [tx + px * uw, ty + py * uw]])] }, { pay: o.pay ?? 2, payA: .4 }); }
// yürüyen figürün fazı (ayak kaymaz: adım uzunluğu ≈ .68 boy; P063 ile aynı oran)
const H_faz = (dx, boy) => dx / (boy * .68);
// kıvılcım / kül parçacıkları (tohumlu): yükselen ates noktaları; a görünürlük
function H_kivilcim(R, x0, x1, y0, h, d, a, tohum = 1) { if (a <= .01 || d < 0) return; const r = rng(tohum);
  for (let i = 0; i < 40; i++) { const x = x0 + r() * (x1 - x0), sp = .6 + r() * .8, u = clamp(d * sp / 1.6), yy = y0 - u * h * (.6 + r() * .6), xx = x + Math.sin(d * 3 + i) * 14 + u * 40, s = 9 * (1 - u * .5) + r() * 4;
    if (u < 1) R.ates(H_P.ell(xx, yy, s, s), .9, { a: a * (1 - u) }); } }
// düşen kül tozu (yavaş, sürekli): açık kısa çizgiler
function H_kul(R, t, x0, x1, y0, y1, a = .5, tohum = 3) { const r = rng(tohum); for (let i = 0; i < 40; i++) { const x = x0 + r() * (x1 - x0), sp = 30 + r() * 40, y = y0 + ((t * sp + r() * (y1 - y0)) % (y1 - y0)), dr = Math.sin(t * .9 + i) * 10;
  R.cizgi(H_P.poly([[x + dr, y], [x + dr + 3, y + 5]], false), 2.4, .84, a * (.4 + r() * .6)); } }

// ═══ SARAY-AVLU (P091, P092): tek dünya ═══
const H_AV = { zy: 900 };
function H_avlu(R, t, o = {}) { const zy = H_AV.zy;
  R.kat(0, .35, 0); R.tonGrad(H_P.rect(-1600, -1000, 5200, 1400), .56, .72, -300, 240); F_duman(R, 200, 170, 1.1, t, 31, .52, .45); F_duman(R, 1500, 140, 1.0, t, 32, .52, .45);
  R.kat(1, .75, .4); R.ton(H_P.rect(-1600, 240, 5200, zy - 240), .56, 1, { kw: 3 }); R.ton(H_P.rect(-1600, 206, 5200, 44), .4, 1, { kw: 3 });
  for (let k = 1; k < 5; k++) R.cizgi(H_P.poly([[-1600, 250 + k * 64], [3600, 250 + k * 64]], false), 1.5, .48, .35);   // taş sıraları
  for (let i = -6; i < 16; i++) { const x = i * 290 - 70; R.ton(E_kemer(x, zy, 160, 560), .3, 1, { kw: 3 }); R.ton(E_kemer(x + 14, zy, 132, 590), .2, 1, { kenar: false }); }   // revak kemerleri (iç karanlık)
  R.ton(H_P.rect(-1600, zy, 5200, 900), .64, 1, { kenar: false }); R.ton(H_P.rect(-1600, zy - 8, 5200, 12), .42, 1, { kenar: false });
  for (let k = 1; k < 6; k++) R.cizgi(H_P.poly([[-1600, zy + k * k * 7 + k * 16], [3600, zy + k * k * 7 + k * 16]], false), 1.4, .5, .4);
  for (let i = -16; i < 20; i++) R.cizgi(H_P.poly([[960 + i * 110, zy], [960 + i * 260, 1500]], false), 1.4, .5, .3);
}
// P091 (377,32; 5,15 sn) orta: muhafızlar düzensiz küme (sıra yok), pelerinler rüzgârda, mızraklar eğik.
// `muhafızları`nda küme karanlıktan ışığa çıkar; `bekliyor`da mızrak uçları ve miğferler bir yana döner; `katılmıyorlar`da öbür yana (kimseye katılmazlar)
const H_P91 = [[470, 880, 350, -1, -.15, 0], [705, 886, 362, 1, .1, 1], [1010, 876, 344, -1, -.2, 0], [1245, 884, 356, 1, .05, 0], [1455, 880, 346, -1, -.1, 1], [590, 975, 470, 1, .14, 1], [880, 992, 492, -1, -.08, 0], [1125, 968, 480, 1, .18, 1], [1365, 986, 466, -1, -.12, 0]];   /* iki derinlik, düzensiz (sıra ve saf yok) */   // x, y, boy, ilk yön, ilk mızrak açısı, kalkan
pf('P091', (R, st) => { const t = st.t, mu = ey(st, 'muhafizlari', .5), B = E_(st, 'bekliyor'), K = E_(st, 'katilmiyorlar');
  R.havuz(1000, 500, lerp(380, 1150, mu), { kar: lerp(.8, .42, mu), isi: .08 + .1 * mu, renk: '255,226,180' }); R.kenarIsik({ katlar: [3], d: 3, r: 1200, a: .15 + .65 * mu, x: 1500, y: 120 });
  H_avlu(R, t);
  R.kat(3, 1, .7);
  H_P91.map((g, i) => [g, i]).sort((a, b) => a[0][1] - b[0][1]).forEach(([[x, y, boy, f0, a0, kal], i]) => { const dB = fT(t) - B - i * .015, dK = fT(t) - K - i * .015, uB = E.out3(clamp(dB / .45)), uK = E.out3(clamp(dK / .45));
    const f = dK >= 0 ? -1 : dB >= 0 ? 1 : f0, a = lerp(lerp(a0, .3 + (i % 3) * .04, uB), -.3 - (i % 2) * .05, uK);
    H_asker(R, { x, y, boy, f, poz: 'dur', mig: 'kubbe', kalkan: !!kal, mizrak: a, mL: 1.32, ruzgar: .35 + .18 * Math.sin(t * 1.4 + i * 1.7), basEgim: .03 * Math.sin(t * .8 + i) }); });
}, { muhafizlari: [300, 300, 1340, 760], bekliyor: [300, 0, 1340, 460], katilmiyorlar: [300, 0, 1340, 460] },
  [[0, { x: 970, y: 560, z: 1.0 }], [1, { x: 990, y: 575, z: 1.07 }, E.lin]]);

// P092 (382,47; 5,69 sn) geniş: saray avlusu; birlikler içeride bekler, iki koyu flama rüzgârda. `komutan`da iki komutan öne yürür (tüylü miğferli Belisarius;
// sorguçsuz konik miğfer + düz yüzlü kalkanlı ikinci komutan); `adamları`nda arkalarında iki küme eğik mızrak kesiği kalkar; `Belisarius`ta tüylü miğfer ışık alır, tüy rüzgârla açılır
pf('P092', (R, st) => { const t = st.t, lt = t - st.at, km = ey(st, 'komutan', 1.0, E.out2), ad = fT(t) - E_(st, 'adamlari'), be = ey(st, 'belisarius', .55, E.out2), { zy } = H_AV;
  R.havuz(lerp(980, 900, be), lerp(560, 700, be), lerp(1300, 900, be), { kar: lerp(.42, .5, be), isi: .12 + .12 * be, renk: '255,226,180' }); R.kenarIsik({ katlar: [3, 4], d: 3, r: 1400, a: .55, x: 1600, y: 100 });   /* `Belisarius`ta ışık ona toplanır, ışığa adım atar */
  H_avlu(R, t);
  // birlikler (arka, duvarın dibinde): iki küme; flamalar kümelerin içinden yükselir, bez başların üstünde
  R.kat(2, .9, .5);   /* flama yok: direk + üstte yatay bez küçük boyda darağacı okunuyordu */
  for (const [x0, x1, th, sg] of [[-260, 650, 921, -1], [1230, 2200, 922, 1]]) { E_serit(R, { y: zy + 4, x0, x1, s: 17, tohum: th, t, dalga: .12, dagink: true, yj: 1.2 }); E_serit(R, { y: zy + 46, x0: x0 + 40, x1: x1 - 60, s: 21, tohum: th + 7, t, dalga: .12, dagink: true, yj: 1.4 });
    for (let i = 0; i < 9; i++) { const u = E.out3(clamp((ad - i * .03) / .35)), L = 210 * u; if (L > 4) E_mizrak(R, x0 + 60 + i * (x1 - x0 - 120) / 8 + (i % 2) * 30, zy + 10 - (i % 3) * 14, L * 1.25, sg * (.26 + (i % 3) * .06), { w: 6 }); } }
  // iki komutan: öne (kameraya doğru) ve birbirine doğru yürür
  R.kat(3, 1, .7); const w = km, yuru = w > 0 && w < 1, by = lerp(990, 1070, w), bb = lerp(330, 372, w);
  H_asker(R, { x: lerp(1205, 1120, w), y: by + 8, boy: bb * .98, f: -1, poz: yuru ? 'yuru' : 'dur', faz: H_faz(85 * w, bb), go: yuru ? 1 : 0, mig: 'konik', kalkan: true, ruzgar: .2 * Math.sin(t * 1.3) });
  H_belisarius(R, { x: lerp(735, 830, w) + 70 * be, y: by + 16 * be, boy: bb, f: 1, poz: yuru || (be > 0 && be < 1) ? 'yuru' : 'dur', faz: H_faz(95 * w + 70 * be, bb), go: yuru || (be > 0 && be < 1) ? 1 : 0, isik: lerp(.15, 1, be), tuy: lerp(.15, 1, be), t });
  // v3: `Belisarius`ta sağdaki komutan ve arka kemerler yarım ton gölgeye çekilir; ışık yalnız onun çevresinde kalır
  if (be > 0) { const bx = lerp(735, 830, w) + 70 * be, byy = by + 16 * be - bb * .55; R.kat(5, 1, 0); E_dol(R, H_P.P(q => { q.rect(-1400, -800, 4800, 2600); q.ellipse(bx - 40, byy, bb * 1.0, bb * 1.3, 0, 0, TAU, true); }), 'rgb(22,16,11)', .4 * be, 90); }   /* yumuşak kenarlı (sert oval hale okunmasın) */
}, { komutan: [680, 640, 600, 440], adamlari: [1240, 640, 960, 220], belisarius: [770, 630, 150, 140] },
  [[0, { x: 900, y: 560, z: .82 }], [1, { x: 1050, y: 560, z: .84 }, E.lin]]);

// ═══ GEÇİT (P093) ═══
// P093 (388,16; 4,68 sn) orta: Belisarius geçitte yürür (takip). `Hypatios'a`da yukarıdaki kemerli açıklıktan duman çekilir: uzakta loca ve alnında açık burma bantlı Hypatios;
// `istiyor`da adımı hızlanır, miğferi açıklığa doğru kalkar; `kapı`da geçidi kapatan ağır kapı ışık alır, önünde iki kalkanlı figür belirir (kapı D'nin sürgü diliyle: kasaya bağlı çubuk)
const H_GC = { zy: 900, wx: 1380, ww: 300, wy0: 170, wy1: 540, kx: 1700, kw: 260, kh: 540 };
pf('P093', (R, st) => { const t = st.t, lt = fT(t) - st.at, hy = ey(st, 'hypatiosa', .5), I = E_(st, 'istiyor') - st.at, Kp = E_(st, 'kapi') - st.at, kp = ey(st, 'kapi', .45), is = ey(st, 'istiyor', .3), { zy, wx, ww, wy0, wy1, kx, kw, kh } = H_GC;
  R.havuz(lerp(900, 1700, kp), 480, 1200, { kar: .55, isi: .1 + .1 * kp, renk: '255,214,160' }); R.kenarIsik({ katlar: [3, 4], d: 3, r: 1100, a: .55, x: wx + ww / 2, y: wy0 + 150 });
  // geçit: koyu taş duvar, tavan kemeri, döşeme
  R.kat(0, .6, 0); R.ton(H_P.rect(-1200, -600, 4400, 2200), .3, 1, { kenar: false }); for (let k = 0; k < 9; k++) R.cizgi(H_P.poly([[-1200, 120 + k * 88], [3200, 120 + k * 88]], false), 1.5, .24, .5);
  R.ton(H_P.rect(-1200, -600, 4400, 700), .2, 1, { kenar: false });
  // yukarıdaki kemerli açıklık: uzak Hipodrom (soluk gök, tribün bandı, loca, tahtta Hypatios)
  const pen = E_kemer(wx, wy1, ww, wy0); R.kat(1, .6, 0); R.klipYol(pen); R.ton(H_P.rect(wx - 20, wy0 - 20, ww + 40, wy1 - wy0 + 40), .8, 1, { kenar: false });
  R.ton(H_P.rect(wx - 20, 380, ww + 40, 200), .52, 1, { kenar: false }); { const r = rng(93); for (let i = 0; i < 70; i++) R.ton(H_P.ell(wx + r() * ww, 392 + Math.floor(r() * 4) * 26 + r() * 6, 4, 5), .34, 1, { kenar: false }); }
  R.ton(H_P.rect(wx + 120, 300, 110, 170), .38, 1, { kw: 2 }); R.ton(H_P.rect(wx + 132, 318, 86, 120), .2, 1, { kenar: false }); R.ton(H_P.rect(wx + 110, 434, 130, 24), .5, 1, { kenar: false });
  F_hypatios(R, { x: wx + 172, y: 436, boy: 78, f: -1, poz: 'otur', egim: -.2, bant: 1, pay: 1 });
  R.ton(H_P.rect(wx + 100, 448, 150, 30), .46, 1, { kenar: false });   // loca parapeti
  HIPO.dumanPerde(R, t, wy0 + 60, wy1 - 20, 1 - .92 * hy, 7); if (hy < 1) R.ton(H_P.rect(wx - 20, wy0 - 20, ww + 40, wy1 - wy0 + 40), .6, .85 * (1 - hy), { kenar: false });   /* duman açıklığı örter; `Hypatios'a`da çekilir */
  R.klipBitir(); R.ton(H_P.P(q => { q.rect(wx - 40, wy0 - 40, ww + 80, wy1 - wy0 + 60); H_kemerDelik(q, wx, wy1, ww, wy0); }), .38, 1, { kw: 3 });   // açıklığın taş çerçevesi (içi delik)
  R.kat(2, 1, .3); R.ton(H_P.rect(-1200, zy, 4400, 700), .5, 1, { kenar: false }); for (let i = -12; i < 20; i++) R.cizgi(H_P.poly([[i * 140, zy], [i * 140 - 300, 1400]], false), 1.4, .4, .35);
  // ağır kapı (tek kanat, kapalı) + kasaya bağlı sürgü; `kapı`da ışık alır
  D_kapi(R, kx, zy, kw, kh, 0, lerp(.28, .5, kp), .12); D_surgu(R, kx + kw - 110, zy - kh * .44, 150, 0, .2);
  // Belisarius: yürür; `istiyor`da hızlanır, `kapı`da yavaşlayıp durur
  const xI = 300 + 170 * I, xK = xI + 300 * (Kp - I), bx = lt < I ? 300 + 170 * lt : lt < Kp ? xI + 300 * (lt - I) : xK + 75 * (1 - Math.pow(1 - clamp((lt - Kp) / .5), 2));
  R.kat(3, 1, .7); H_belisarius(R, { x: bx, y: zy + 8, boy: 560, f: 1, poz: lt < Kp + .5 ? 'yuru' : 'dur', faz: H_faz(bx - 300, 560), go: lt < Kp + .45 ? 1 : 0, isik: lerp(.5, 1, is), tuy: lerp(.4, 1, is), basEgim: lerp(.14, -.1, is), t });
  // kapının önündeki iki kalkanlı figür: `kapı`da karanlıktan yana adımla belirir
  R.kat(4, 1, .7); if (kp > 0) for (const [x, f, d] of [[kx + 30, -1, 0], [kx + 190, -1, .06]]) { const u = E.out3(clamp((fT(t) - E_(st, 'kapi') - d) / .4)); H_asker(R, { x: x + 160 * (1 - u), y: zy + 12, boy: 470, f, poz: 'dur', mig: 'kubbe', kalkan: true, mizrak: -.22, mL: 1.2, payA: .5 * u }); }
}, { hypatiosa: [1380, 170, 300, 370], istiyor: [600, 230, 240, 260], kapi: [1640, 340, 420, 580] },
  [[0, { x: 700, y: 560, z: 1.0 }], [1, { x: 1250, y: 560, z: 1.04 }, E.lin]]);

// ═══ KAPI (P094) ═══
// P094 (392,84; 4,66 sn) yakın, nesne: kapı kanadı ve kasaya bağlı sürgü, önünde iki düz yüzlü kalkan ve eğik mızrak uçları; meşale ışığı kayıyor.
// `açın`da kanat dışarıdan gelen bir vuruşla sarsılır, üst kenarından tozu dökülür (vuran gösterilmez); `duymazdan`da kalkanlar yerinde, mızrak uçları kapıdan öbür yana döner
pf('P094', (R, st) => { const t = st.t, lt = t - st.at, A = fT(t) - E_(st, 'acin'), du = ey(st, 'duymazdan', .5), x = 560, w = 800, h = 980, y = 1060;
  const fl = Math.sin(t * 2.3) * 14; R.havuz(lerp(520, 1380, lt / 4.66) + fl, 480, 950, { kar: .6, isi: .26, renk: '255,190,120' });
  R.kat(0, .8, 0); R.ton(H_P.rect(-800, -600, 3600, 2400), .34, 1, { kenar: false }); for (let k = 0; k < 14; k++) R.cizgi(H_P.poly([[-800, k * 90 - 40], [3000, k * 90 - 40]], false), 1.6, .26, .5);
  // kasa (ortası delik) + kanat: `açın`da sarsıntı (sönümlü)
  R.kat(1, 1, .4); R.ton(H_P.P(q => { q.rect(x - 40, y - h - 40, w + 80, h + 80); q.rect(x, y - h, w, h); }), .24, 1, { kw: 4 });
  const sar = A > 0 ? Math.sin(A * 42 + .6) * 20 * Math.exp(-A * 5) : 0; R.ton(H_P.rect(x + sar, y - h + sar * .3, w, h), .36, 1, { kw: 3 });
  for (let i = 0; i < 3; i++) R.ton(H_P.rect(x + 70 + sar, y - h + 70 + i * 300, w - 140, 250), .4, 1, { kw: 2 });   /* üç yatay pano (tek kanat; orta dikiş yok, haç okunmaz) */
  D_surgu(R, x + w - 140 + sar, y - h * .43, 200, 0, .2);   /* sürgü kasaya bağlı: kanadın sağ kenarından kasaya geçer, uçlarında kelepçe */
  // dökülen toz (üst kenardan)
  R.kat(2, 1, 0); if (A > 0) { const r = rng(94); for (let i = 0; i < 34; i++) { const px = x + 40 + r() * (w - 80), d = A - r() * .15; if (d <= 0) continue; const py = y - h + 6 + 420 * d * d + 60 * d, a = clamp(1 - d / 1.3);
    if (a > 0) R.ton(H_P.ell(px + Math.sin(d * 4 + i) * 8, py, 6 + r() * 5, 7 + r() * 5), .84, a, { kenar: false }); } }
  // mızrak uçları (alttan, eğik) ve iki kalkan
  R.kat(3, 1, .7); for (const [cx, cy, r] of [[790, 1000, 165], [1190, 1022, 160]]) R.koyu(H_P.sp([[cx - r * 1.5, 1300], [cx - r * 1.48, cy - r * .05], [cx - r * 1.2, cy - r * .55], [cx - r * .6, cy - r * .8], [cx + r * .6, cy - r * .8], [cx + r * 1.2, cy - r * .55], [cx + r * 1.48, cy - r * .05], [cx + r * 1.5, 1300]], true, .8), { pay: 3, payA: .5 });   /* kalkanın arkasında askerin omuz kenarları (baş kalkanın ardında eğik) */
  H_kalkan(R, 790, 1000, 165); H_kalkan(R, 1190, 1022, 160);
  R.kat(4, 1, .6); [[640, -.2], [990, -.14], [1330, -.24]].forEach(([bx, a0], i) => { const a = lerp(a0, .3 + i * .03, E.out3(clamp((fT(t) - E_(st, 'duymazdan') - i * .05) / .45))); E_mizrak(R, bx, 1560, 1150, a, { w: 6 }); });   /* mızraklar kalkanların önünden kadraj altına iner (sap kalkanda bitmez: lolipop okunuyordu) */
}, { acin: [560, 40, 820, 420], duymazdan: [460, 240, 1000, 420] },
  [[0, { x: 960, y: 560, z: 1.0 }], [1, { x: 965, y: 562, z: 1.06 }, E.lin]]);

// ═══ SARAY ODASI (P095 + P096) ═══
// P095 (397,50; 7,49 sn) orta → yakın: Belisarius yürüyerek geri gelir; `dönüyor`da Jüstinyen'in önünde durur; `imparatora`da Jüstinyen'in başı ona döner;
// `kaybedildi`de Belisarius'un miğfer tüyü kendi ağırlığıyla iner. Sonra kamera Jüstinyen'in omzu ve tablionuna, yan duvardaki isli tunç kapıya kayar (baş kadraj dışında);
// kül tozu iniyor, kapının üstünde kömürleşmiş kirişler yatık ve paralel; `yoldan`da tunç kapıya yan ışık düşer
const H_ODA = { zy: 960, jx: 1180, kx: 1500, kw: 380, kh: 760 };
pf('P095', (R, st) => { const t = st.t, lt = fT(t) - st.at, D = E_(st, 'donuyor') - st.at, im = fT(t) - E_(st, 'imparatora'), kb = ey(st, 'kaybedildi', .6, E.out2), yo = ey(st, 'yoldan', .5), { zy, jx, kx, kw, kh } = H_ODA;
  R.havuz(lerp(900, 1500, clamp((lt - 4.2) / 1.4)), 460, 1300, { kar: .44, isi: .14, renk: '255,224,176' }); R.kenarIsik({ katlar: [3], d: 3, r: 1200, a: .5, x: 300, y: 200 });
  R.kat(0, .85, 0); BIZANS.oda(R, t, { zy }); BIZANS.sutun(R, 60, zy, 200); BIZANS.sutun(R, 2040, zy, 200);
  // tunç kapı (Khalke; tek kanat, isli, iki pano), üstünde yatık ve paralel kömürleşmiş kirişler
  R.kat(1, .9, .4); R.ton(H_P.rect(kx - 30, zy - kh - 30, kw + 60, kh + 30), .26, 1, { kw: 4 }); R.ton(H_P.rect(kx, zy - kh, kw, kh), .32, 1, { kw: 3 });
  R.ton(H_P.rect(kx + 40, zy - kh + 50, kw - 80, kh * .42), .37, 1, { kw: 2 }); R.ton(H_P.rect(kx + 40, zy - kh * .48, kw - 80, kh * .4), .37, 1, { kw: 2 });
  { const r = rng(95); for (let i = 0; i < 9; i++) R.ton(H_P.ell(kx + 30 + r() * (kw - 60), zy - kh + 20 + r() * 160, 30 + r() * 40, 12 + r() * 14, r() - .5), .26, .5, { kenar: false }); }   /* is lekeleri (üst kenarda yatık) */
  for (let i = 0; i < 6; i++) for (const yy of [zy - kh + 34, zy - 30]) R.ton(H_P.ell(kx + 40 + i * (kw - 80) / 5, yy, 7, 7), .56, 1, { kenar: false });   // perçin dizisi (yalnız üst ve alt kenarda)
  if (yo > 0) E_dol(R, H_P.poly([[kx, zy - kh], [kx + kw * .78, zy - kh], [kx + kw * .62, zy], [kx, zy]]), 'rgba(255,214,150,.6)', yo, 0);   // yan ışık (soldan)
  // Jüstinyen ve Belisarius
  R.kat(3, 1, .7); const jf = im >= 0 ? -1 : 1;
  D_just(R, { x: jx, y: zy, boy: 640, f: jf, basEgim: .03 * Math.sin(t * .7), ruzgar: .06 * Math.sin(t * .9) }, { isik: .5 });
  const bx = lt < D ? 230 + 440 * lt : 230 + 440 * D + 66 * (1 - Math.pow(1 - clamp((lt - D) / .3), 2)), yuru = lt < D + .28;
  H_belisarius(R, { x: bx, y: zy + 4, boy: 610, f: 1, poz: yuru ? 'yuru' : 'dur', faz: H_faz(bx - 230, 610), go: yuru ? 1 : 0, isik: lerp(.85, .3, kb), tuy: lerp(1, 0, kb), basEgim: lerp(0, .16, kb), t });
  R.kat(5, 1, 0); H_kul(R, t, 900, 2100, -100, 980, .3 + .4 * clamp((lt - 4) / 1.5), 95);
}, { donuyor: [500, 300, 400, 700], imparatora: [1060, 280, 260, 400], kaybedildi: [670, 280, 150, 130], yoldan: [1500, 200, 380, 760] },
  [[0, { x: 960, y: 560, z: 1.0 }], ['@kaybedildi+0.6', { x: 990, y: 575, z: 1.05 }, E.lin], ['@kaybedildi+1.9', { x: 1450, y: 660, z: 2.1 }, E.io2], [1, { x: 1478, y: 664, z: 2.17 }, E.lin]]);

// ═══ YIKINTI (P097) ═══
// P097 (404,99; 6,59 sn) geniş: yanmış binaların yıkıntıları (koyu kirişler açık kül zemininin önünde; yatık ve paralel, dik açıyla kesişmez); Belisarius ve adamları yürür (yanal takip).
// `yanan`da kirişlerden kıvılcım kalkar; `yıkıntıları`nda kararmış kemer ışık alır; `kül`de ayaklarının altından kül şeridi kalkar; (molozun: çapa atıldı) ön planda bir taş kayar
const H_YK = { zy: 880, ax: 1300, aw: 260, v: 105 };
pf('P097', (R, st) => { const t = st.t, lt = fT(t) - st.at, Y = fT(t) - E_(st, 'yanan'), yk = ey(st, 'yikintilari', .5), Kl = fT(t) - E_(st, 'kul'), kl = ey(st, 'kul', .5), mo = H_u(st, H_soz(st, 'molozun'), .5, E.out2), { zy, ax, aw, v } = H_YK, gx = 620 + v * lt;
  R.havuz(ax + 60, 430, 1200, { kar: .4, isi: .12 + .14 * yk, renk: '255,218,168' }); R.kenarIsik({ katlar: [4], d: 3, r: 1300, a: .5, x: 1800, y: 150 });
  R.kat(0, .35, 0); R.tonGrad(H_P.rect(-1400, -900, 5600, 3000), .58, .76, -300, 400); E_duman(R, 700, 640, 1.3, t, .7, 97, .66); E_duman(R, 2300, 620, 1.1, t, .6, 98, .66);
  // yıkık duvar siluetleri (kırık tepeli), kirişler yatık ve paralel (aynı açı)
  R.kat(1, .7, .4); { const r = rng(197); let x = -900; while (x < 3600) { const w = 220 + r() * 260, h = 220 + r() * 260, p = []; p.push([x, zy + 20], [x, zy - h * (.6 + r() * .4)]); for (let k = 1; k < 5; k++) p.push([x + w * k / 5, zy - h * (.5 + r() * .5)]); p.push([x + w, zy - h * (.4 + r() * .5)], [x + w, zy + 20]);
      R.ton(H_P.poly(p), .3 + r() * .06, 1, { kw: 3 }); if (r() < .6) R.ton(E_kemer(x + w * .3, zy - h * .15, w * .3, zy - h * .5), .16, 1, { kenar: false }); x += w + 60 + r() * 120; } }
  R.kat(2, .8, .5); { const r = rng(297); for (let i = 0; i < 9; i++) { const x0 = -600 + i * 420 + r() * 120, y0 = zy - 250 - r() * 160, L = 300 + r() * 200, a = .42, c = Math.cos(a), s = Math.sin(a);
      R.koyu(H_P.poly([[x0, y0], [x0 + c * L, y0 + s * L], [x0 + c * L - s * 16, y0 + s * L + c * 16], [x0 - s * 16, y0 + c * 16]]), { pay: 2, payA: .4 }); } }
  // kararmış kemer (yıkıntının ortasında): `yıkıntıları`nda ışık alır
  R.kat(2, .8, .5); R.ton(H_P.P(q => { q.moveTo(ax - 60, zy + 20); q.lineTo(ax - 60, zy - 420); q.lineTo(ax + aw + 60, zy - 450); q.lineTo(ax + aw + 60, zy + 20); q.lineTo(ax + aw, zy + 20); q.lineTo(ax + aw, zy - 380 + aw / 2); q.arc(ax + aw / 2, zy - 380 + aw / 2, aw / 2, 0, Math.PI, true); q.lineTo(ax, zy + 20); q.closePath(); }), lerp(.18, .26, yk), 1, { kw: 4 });
  R.ton(E_kemer(ax, zy + 20, aw, zy - 380), lerp(.3, .78, yk), 1, { kenar: false });   /* kemerin içi: ötedeki gün ışığı açılır */
  if (yk > 0) E_dol(R, H_P.poly([[ax - 60, zy - 450], [ax + aw + 60, zy - 470], [ax + aw + 60, zy], [ax - 60, zy]]), 'rgba(255,222,170,.22)', yk, 0);
  // kül zemini, moloz
  R.kat(3, .9, .3); R.ton(H_P.rect(-1400, zy, 5600, 700), .7, 1, { kenar: false }); { const r = rng(397); for (let i = 0; i < 40; i++) { const x = -900 + r() * 4200, y = zy + 20 + r() * 300, s = 10 + r() * 26; R.ton(H_P.poly([[x - s, y], [x - s * .6, y - s * .7], [x + s * .5, y - s * .8], [x + s, y]]), .42 + r() * .1, 1, { kw: 2 }); } }
  H_kivilcim(R, 900, 2000, zy - 260, 420, Y, 1, 97);
  // Belisarius ve adamları (yürür; mızraklar öne eğik)
  R.kat(4, 1, .7); [[-560, 18, .5], [-420, -6, .4], [-290, 22, .45], [-150, 4, .38]].forEach(([dx, dy, a], i) => { const x = gx + dx; H_asker(R, { x, y: zy + 40 + dy, boy: 280 - i * 2, f: 1, poz: 'yuru', faz: H_faz(v * lt, 280) + i * .27, go: 1, mig: 'kubbe', mizrak: a, mL: 1.25, ruzgar: .2 }); });
  H_belisarius(R, { x: gx, y: zy + 46, boy: 292, f: 1, poz: 'yuru', faz: H_faz(v * lt, 292), go: 1, isik: .8, tuy: .5, t });
  // `kül`de ayakların altından kül kalkar
  R.kat(5, 1, 0); if (Kl > 0) E_toz(R, gx - 260, zy + 80, 800, 110, .55 * (1 - clamp((Kl - .6) / 1.4)), kl, t, 971, .82);
  // ön plan: moloz yığını, `molozun`da üstündeki taş kayar
  R.kat(6, 1.25, .6); { const bx = 2050, by = zy + 230; R.ton(H_P.poly([[bx - 260, by + 120], [bx - 160, by - 40], [bx - 40, by - 70], [bx + 120, by - 30], [bx + 260, by + 120]]), .34, 1, { kw: 4 });
    const sx = bx - 20 - 170 * mo, sy = by - 92 + 120 * mo * mo, ra = -.4 * mo; R.ton(H_P.poly([[-60, 30], [-40, -30], [50, -36], [64, 26]].map(([a, b]) => [sx + a * Math.cos(ra) - b * Math.sin(ra), sy + a * Math.sin(ra) + b * Math.cos(ra)])), .46, 1, { kw: 3 }); }
}, { yanan: [900, 180, 1100, 460], yikintilari: [1340, 380, 440, 540], kul: [300, 820, 1000, 220] },
  [[0, { x: 470, y: 540, z: 1.0 }], [1, { x: 470 + 105 * 6.59, y: 548, z: 1.03 }, E.lin]]);

// ═══ HİPODROM KENARI, REVAK (P098) ═══
// P098 (411,58; 3,84 sn) orta: revak; duman akıyor. `ulaşıyor`da Belisarius revak kemerinin gölgesinden ışığa çıkar; `Locaya`da loca kapısının önünden bir duman şeridi geçer;
// `küçük`te kamera loca kapısına iter (kamera eylemi); (kapalı: çapa atıldı) küçük kapının önünde Hypatios'un adamlarının düz yüzlü kalkanları yan yana kapanır (sürgü yok)
const H_RV = { zy: 900, kx: 1390, kw: 190, kh: 330 };
pf('P098', (R, st) => { const t = st.t, lt = fT(t) - st.at, ul = ey(st, 'ulasiyor', .55, E.out2), L = fT(t) - E_(st, 'locaya'), ka = H_u(st, H_soz(st, 'kapali'), .4), { zy, kx, kw, kh } = H_RV;
  R.havuz(1100, 420, 1300, { kar: .42, isi: .12, renk: '255,222,172' }); R.kenarIsik({ katlar: [3, 4], d: 3, r: 1300, a: .3 + .5 * ul, x: 1400, y: 120 });
  R.kat(0, .4, 0); R.tonGrad(H_P.rect(-1200, -800, 4400, 3000), .56, .72, -300, 300); F_duman(R, 1200, 220, 1.0, t, 41, .52, .5); R.ton(H_P.rect(-1200, 300, 2000, 700), .24, 1, { kenar: false });   /* revak içi (gölge) */
  // tribün sırtı (arkada, baş dokusu) ve loca altının taş duvarı
  R.kat(1, .7, .4); R.ton(H_P.rect(700, 120, 2600, zy - 120), .46, 1, { kw: 3 }); for (let k = 0; k < 4; k++) R.cizgi(H_P.poly([[700, 170 + k * 60], [3300, 170 + k * 60]], false), 4, .3, .7);
  { const fig = []; for (let k = 0; k < 4; k++) for (const F of figurSirasi([[720, 160 + k * 60], [3300, 160 + k * 60]], 9 + k, 980 + k, { sik: 2.3, yj: .9, bas: true, bosluk: .2 })) fig.push(F); R.koyu({ l: fig.map(F => F.P) }, { pay: 2, payA: .3 }); }
  R.ton(H_P.rect(900, 420, 2400, zy - 420), .52, 1, { kw: 4 }); for (let k = 0; k < 6; k++) R.cizgi(H_P.poly([[900, 470 + k * 76], [3300, 470 + k * 76]], false), 1.5, .44, .4);
  { const lo = E.out3(clamp(L / .4)); D_kapi(R, kx, zy, kw, kh, 0, .24, .12); if (lo > 0) { E_dol(R, H_P.P(q => { q.rect(kx - 24, zy - kh - 24, kw + 48, kh + 24); q.moveTo(kx, zy - kh); q.lineTo(kx, zy); q.lineTo(kx + kw, zy); q.lineTo(kx + kw, zy - kh); q.closePath(); }), 'rgba(238,228,206,.5)', lo, 0); } }   /* v4: `Locaya`da ışık yalnız pervaza ve kapının önündeki zemine; kapı yüzü koyu panel kalır (açık iç = açılan kapı okunuyordu) */
  // revak: kalın ayaklar + yuvarlak kemerler (sol), içi gölge
  R.kat(2, .9, .5); R.ton(H_P.P(q => { q.rect(-900, 260, 1700, zy - 240); for (const x of [-560, -160, 240]) H_kemerDelik(q, x, zy + 20, 320, 360); }), .38, 1, { kw: 4 });
  R.ton(H_P.rect(-1200, zy, 4400, 600), .6, 1, { kenar: false }); for (let i = -10; i < 20; i++) R.cizgi(H_P.poly([[i * 160, zy], [i * 160 - 260, 1400]], false), 1.4, .48, .35);
  { const lo = E.out3(clamp(L / .4)); if (lo > 0) E_dol(R, H_P.poly([[kx - 60, zy], [kx + kw + 60, zy], [kx + kw + 140, zy + 90], [kx - 140, zy + 90]]), 'rgba(238,228,206,.4)', lo, 0); }   /* kapının önündeki zemine ışık */
  R.kat(2, .9, 0); HIPO.dumanPerde(R, t, 300, 700, .3, 13);   /* akan duman figürlerin arkasında */
  // Belisarius: kemerin içinden ışığa adım
  R.kat(3, 1, .7); const bx = lerp(400, 600, ul), yuru = ul > 0 && ul < 1;
  H_belisarius(R, { x: bx, y: zy + 8, boy: 540, f: 1, poz: yuru ? 'yuru' : 'dur', faz: H_faz(bx - 400, 540), go: yuru ? 1 : 0, isik: lerp(.1, .85, ul), tuy: lerp(.3, 1, ul), t });
  E_dol(R, H_P.P(q => { q.moveTo(240, zy + 20); q.lineTo(240, 520); q.arc(400, 520, 160, Math.PI, 0); q.lineTo(560, zy + 20); q.closePath(); }), 'rgb(16,12,9)', .55 * (1 - ul), 0);   /* kemer gölgesi (çıkınca kalkar) */
  // Hypatios'un adamları: kapının önünde, kalkanlar `kapalı`da yan yana kapanır
  R.kat(4, 1, .7); for (const [x0, x1, f] of [[kx - 90, kx + 30, -1], [kx + kw + 90, kx + 112, -1]]) H_asker(R, { x: lerp(x0, x1, ka), y: zy + 10, boy: 360, f, poz: 'dur', mig: false, kalkan: true, ruzgar: .15 * Math.sin(t * 1.5 + x0) });
  // akan duman; `Locaya`da kapının önünden bir şerit geçer
  /* v3: `Locaya`daki yarı saydam duman şeridi kalktı (kama biçimli açık leke okunmuyordu); yerine loca kapısı ışık alır */
}, { ulasiyor: [260, 280, 560, 640], locaya: [1340, 540, 300, 460], kucuk: [1080, 360, 700, 600] },
  [[0, { x: 960, y: 560, z: 1.0 }], ['@kucuk', { x: 990, y: 565, z: 1.02 }, E.lin], ['@kucuk+0.55', { x: 1430, y: 700, z: 1.42 }, E.out3], [1, { x: 1440, y: 704, z: 1.46 }, E.lin]]);

// ═══ P099: Belisarius arkadan, bel ile miğfer arası (yakın) ═══
// `çekiyor`da kılıç pelerin altındaki kınından kayıp askıya paralel çapraz yükselir (uç omuz hizasının üstünde, baştan uzak); `kalabalığın`da arkada odak dışı kalabalık
// bir kademe sıklaşır; `yürüyor`da kabza ve tüy kalabalığa doğru kadrajdan çıkar, adamlarının mızrak uçları aynı yöne akar (alt)
pf('P099', (R, st) => { const t = st.t, ck = ey(st, 'cekiyor', .45), kl = ey(st, 'kalabaligin', .4), Y = fT(t) - E_(st, 'yuruyor'), yu = clamp(Y / .9);
  R.havuz(1300, 300, 1500, { kar: .38, isi: .14, renk: '255,220,170' }); R.kenarIsik({ katlar: [4], d: 5, r: 1900, a: .85, x: 1700, y: 60 });
  R.kat(0, .2, 0); R.tonGrad(H_P.rect(-1200, -800, 4400, 3000), .56, .7, -200, 500); R.kat(1, .3, 0); R.ton(H_P.rect(-1200, 380, 4400, 330), .44, 1, { kenar: false });
  { const r = rng(99); for (let i = 0; i < 160; i++) R.ton(H_P.ell(-600 + r() * 3200, 410 + Math.floor(r() * 5) * 58 + r() * 8, 9, 11), .36, 1, { kenar: false }); } R.sis(.35, '214,198,170');
  // odak dışı kalabalık şeridi (açık tonlu kesik; `kalabalığın`da ikinci şerit alttan kalkar)
  R.kat(2, .45, 0); R.ton(H_P.rect(-1200, 760, 4400, 900), .62, 1, { kenar: false });
  E_serit(R, { y: 860, x0: -600, x1: 2600, s: 30, tohum: 991, t, ton: .4, dalga: .3, sopa: .1 }); if (kl > 0) E_serit(R, { y: 905 + 220 * (1 - kl), x0: -600, x1: 2600, s: 34, tohum: 992, t, ton: .34, dalga: .3, sopa: .14 }); R.sis(.3, '214,198,170');
  // Belisarius (büyük; bel üstü kadrajda, yüz yok)
  R.kat(4, 1, .8); const bx = 820 + 1700 * yu * yu; H_belisarius(R, { x: bx, y: 1680, boy: 1350, f: 1, poz: yu > 0 && yu < 1 ? 'yuru' : 'dur', faz: H_faz(bx - 820, 1350), go: yu > 0 && yu < 1 ? 1 : 0, isik: 1, tuy: 1, kilic: ck, t });
  if (ck > 0) { const S = 1350, a1 = [bx - S * .075, 1680 - S * .5], kx = a1[0] - S * .006, ky = a1[1] + S * .01, th = lerp(.7, 1.05, ck), kL = S * lerp(.07, .5, ck), ke = [kx + Math.cos(th) * kL, ky - Math.sin(th) * kL];
    D_ust(R, H_P.poly([[kx - S * .004, ky], [kx + S * .004, ky + S * .003], [ke[0] + S * .0035, ke[1]], [ke[0] - S * .0035, ke[1] - S * .002]]), R.renk(.86)); }   /* bıçak açık tonlu (gökte okunsun) */
  // adamlarının mızrak uçları (alt): `yürüyor`da aynı yöne akar
  R.kat(5, 1.1, .6); for (let i = 0; i < 6; i++) { const d = clamp((Y - .1 - i * .05) / 1.1), x = -520 + i * 230 + 2000 * E.in2(d); E_mizrak(R, x, 1500, 700, .5 + (i % 2) * .06, { w: 8 }); }
}, { cekiyor: [700, 160, 620, 560], kalabaligin: [1180, 650, 740, 400], yuruyor: [400, 100, 1100, 900] },
  [[0, { x: 960, y: 540, z: 1.0 }], [1, { x: 990, y: 545, z: 1.05 }, E.lin]]);

// ═══ HİPODROMUN ÖBÜR UCU (P100 + P101) ═══
// P100 (418,97; 5,79 sn) geniş → ayrıntı: tribün içinden (tepeden değil); önde kalabalığın sırtları sallanıyor. (gören: çapa atıldı) uzak tribünde başlar öbür uca döner;
// `komutan`da öbür uçtaki kapı açılır, içinde ikinci komutanın konik miğferli, kalkanlı silueti ışığa çıkar; `giriyor`da konik miğferli birlik kapıdan çıkıp kuma yürür.
// Kamera kemere iter (ayrıntı): kemerin altından geçen birliğin yalnız gölgesi; ÖLÜM KAPISI ekran yazısı (`ölüm`de); `Kapısı`nda kemerin gölgesi kumun üstüne uzanır
const H_UC = { wy: 610, wt: 400, gx: 1300, gw: 150, gt: 470 };
pf('P100', (R, st) => { const t = st.t, lt = fT(t) - st.at, go = H_u(st, H_soz(st, 'goren'), .6), km = ey(st, 'komutan', .5), G = fT(t) - E_(st, 'giriyor'), kp = ey(st, 'kapisi', .55, E.out2), { wy, wt, gx, gw, gt } = H_UC;
  R.havuz(gx, 520, 1300, { kar: .36, isi: .12, renk: '255,224,176' }); R.kenarIsik({ katlar: [3], d: 2, r: 900, a: .6, x: gx, y: gt });
  R.kat(0, .4, 0); R.tonGrad(H_P.rect(-1200, -800, 4400, 1300), .58, .74, -300, 260); F_duman(R, 400, 120, 1.0, t, 51, .52, .45);
  // uzak tribün: basamaklar + baş sıraları; (gören) başlar öbür uca döner
  R.kat(1, .8, .4); R.ton(H_P.rect(-1200, 170, 4400, wt - 170), .44, 1, { kenar: false }); for (let k = 0; k < 5; k++) { R.cizgi(H_P.poly([[-1200, 214 + k * 46], [3200, 214 + k * 46]], false), 4, .28, .8); R.cizgi(H_P.poly([[-1200, 210 + k * 46], [3200, 210 + k * 46]], false), 1.5, .72, .6); }
  for (let k = 0; k < 5; k++) E_serit(R, { y: 206 + k * 46, x0: -900, x1: 3000, s: 5.5 + k * .4, tohum: 510 + k, t, don: go, dalga: .15, kol: .04, ton: .26, dagink: true, yj: .8 });
  // arena duvarı ve kemerli kapı (tek kanat); içi gün ışığı
  R.kat(2, .9, .4); R.ton(H_P.P(q => { q.rect(-1200, wt, 4400, wy - wt); q.moveTo(gx - gw / 2, wy); q.lineTo(gx - gw / 2, gt + gw / 2); q.arc(gx, gt + gw / 2, gw / 2, Math.PI, 0); q.lineTo(gx + gw / 2, wy); q.closePath(); }), .5, 1, { kw: 3 });
  for (let i = -8; i < 20; i++) R.cizgi(H_P.poly([[i * 180, wt + 10], [i * 180, wy - 10]], false), 1.4, .42, .35); R.ton(H_P.rect(-1200, wt, 4400, 14), .6, 1, { kenar: false });
  R.ton(E_kemer(gx - gw / 2, wy, gw, gt), .76, 1, { kenar: false });   /* kemerin içi: öbür yandaki gün ışığı (siluet okunsun) */
  // kemer içinden geçenlerin gölgesi (yalnız gölge; beden yok): ayrıntıda
  R.klipYol(E_kemer(gx - gw / 2, wy, gw, gt)); R.ton(H_P.rect(gx - gw, wy - 26, gw * 2, 30), .62, 1, { kenar: false });   /* geçidin döşemesi */
  for (let i = 0; i < 5; i++) { const ph = lt - 2.7 - i * .34; if (ph < 0 || ph > 1.2) continue; const sx = gx + gw / 2 + 40 - ph * 210, sy = wy - 3;
    E_dol(R, H_P.poly([[sx - 6, sy], [sx + 6, sy], [sx + 34, sy - 18], [sx + 22, sy - 20]]), 'rgb(40,28,18)', .5, 0); } R.klipBitir();   /* geçenlerin yalnız gölgesi: döşemede kısa yatık lekeler (beden yok) */
  // kanat: menteşe solda; `komutan`da açılır
  const ww = gw * (1 - .86 * km); R.ton(H_P.P(q => { q.moveTo(gx - gw / 2, wy); q.lineTo(gx - gw / 2, gt + gw / 2); q.arc(gx, gt + gw / 2, gw / 2, Math.PI, Math.PI * 1.5); q.lineTo(gx - gw / 2 + ww, gt); q.lineTo(gx - gw / 2 + ww, wy); q.closePath(); }), .3, 1, { kw: 2 });
  // kum
  R.kat(3, .95, .3); R.ton(H_P.rect(-1200, wy, 4400, 700), .72, 1, { kenar: false }); { const r = rng(7); for (let i = 0; i < 40; i++) { const y = wy + 20 + r() * 300, x = -600 + r() * 3000, l = 40 + r() * 120; R.cizgi(H_P.poly([[x, y], [x + l, y + 1]], false), 1.4, .6, .35); } }
  if (kp > 0) E_dol(R, H_P.P(q => { const L = 120 * kp; q.moveTo(gx - gw / 2 - 30, wy); q.lineTo(gx + gw / 2 + 30, wy); q.lineTo(gx + gw / 2 + 30 + L * .5, wy + L); q.lineTo(gx - gw / 2 - 30 + L * .5, wy + L); q.closePath(); }), 'rgb(30,20,12)', .45, 0);   // kemerin gölgesi kuma uzanır
  // ikinci komutan (kapının içinde, ışığa çıkar) ve birlik (kapıdan çıkıp sola, kuma yürür)
  R.kat(4, 1, .7); if (km > 0 && G < .1) H_asker(R, { x: gx + 6, y: wy + 4, boy: 118, f: -1, poz: 'dur', mig: 'konik', kalkan: true, isik: km, payA: .5 });
  if (G > 0) for (let i = 0; i < 5; i++) { const d = G - i * .1; if (d < 0) continue; const x = gx - 380 * d, y = wy + 4 + 70 * d; if (x < 700) continue; H_asker(R, { x, y, boy: 118 + 12 * d, f: -1, poz: 'yuru', faz: H_faz(380 * d, 118) + i * .3, go: 1, mig: 'konik', kalkan: i === 0, isik: .6, mizrak: i ? -.3 : null, mL: 1.2 }); }
  // önde: bizim tribünün parapeti ve kalabalığın sırtları (sallanır)
  R.kat(6, 1.12, .6); R.ton(H_P.rect(-1600, 880, 5200, 600), .4, 1, { kw: 4 }); R.ton(H_P.rect(-1600, 872, 5200, 18), .56, 1, { kenar: false });
  E_serit(R, { y: 990, x0: -700, x1: 2700, s: 30, tohum: 1001, t, dalga: .35, sopa: .12, kol: .06 }); E_serit(R, { y: 1110, x0: -800, x1: 2800, s: 40, tohum: 1002, t, dalga: .3, sopa: .1 });
}, { komutan: [1220, 450, 160, 170], giriyor: [900, 560, 450, 200], kapisi: [1150, 605, 300, 140] },
  [[0, { x: 1000, y: 540, z: 1.0 }], ['@giriyor+0.35', { x: 1060, y: 545, z: 1.05 }, E.lin], ['@giriyor+1.5', { x: gxOf(), y: 580, z: 4.5 }, E.io2], [1, { x: gxOf() + 4, y: 584, z: 4.65 }, E.lin]],
  { ust: (ctx, st) => { const O = H_soz(st, 'olum') - .08; if (st.t < O) return; const d = st.t - O, u = clamp(d / .18); ctx.save(); ctx.translate(960, 190); const sc = lerp(1.2, 1, E.out2(u)); ctx.scale(sc, sc); etiket(ctx, 'Ölüm Kapısı', 0, 0, u, { px: 150, align: 'center', golge: 'rgba(0,0,0,.65)', ls: 8 }); ctx.restore(); } });
function gxOf() { return H_UC.gx; }

// ═══ LOCA → KUM (P102 + P103), F_H dünyası ═══
// P102 (424,76; 7,87 sn) orta → yakın: locada alnında açık burma bantlı Hypatios tahtta; loca örtüsü rüzgârda. `Jüstinyen'in`de iki figür gölgeden ışığa çıkar (sol);
// `kuzeni`nde yanına yürürler; `tahttan`da burma bant ışığını yitirir ve alnından düşer (parapetin ardında kaybolur); `indiriyor`da Hypatios'un kâğıdı tahttan aşağı ve yana kayar, taht boş
// (ölüm değil: iz yok). Sonra kamera parapetin üstünden aşağı, sıkışan kümeye iner (omuz altından kırpılır, baş kadraj dışında): `iki`de iki kenardaki mızrak uçları içe eğilir
// (kesişmez); `sıkışıyor`da kümenin kâğıt şeritleri birbirine bastırılıp üst üste biner
const H_K102 = (() => { const r = rng(102), out = []; for (const [y, s, x0, x1] of [[1590, 24, 560, 1820], [1690, 28, 520, 1860], [1800, 33, 480, 1900]]) { let x = x0; while (x < x1) { const w = s * (1.6 + r() * .5); out.push({ x, y: y + (r() - .5) * s * .8, s, w, h: s * (5.2 + r() * 1.4), f: r() < .5 ? -1 : 1, ph: r() * 6, sopa: r() < .18 ? (r() - .5) * 1.4 : null }); x += w * (1.25 + r() * .8); } } return out; })();   /* üç kademe; başlar küçük (tek figür bel üstü büyük değil), aralarında kum; `sıkışıyor`da kapanır */
pf('P102', (R, st) => { const t = st.t, lt = fT(t) - st.at, ju = ey(st, 'justinyenin', .45), Ku = fT(t) - E_(st, 'kuzeni'), ku = E.out2(clamp(Ku / 1.0)), TA = E_(st, 'tahttan'), ta = ey(st, 'tahttan', .35), in_ = ey(st, 'indiriyor', .5, E.out2),
    ik = ey(st, 'iki', .45), sk = ey(st, 'sikisiyor', .5), { lx, lf } = F_H;
  R.havuz(lx - 40, 380, 1200, { kar: .34, isi: .15, renk: '255,226,180' }); R.kenarIsik({ katlar: [3, 6], d: 3, r: 1000, a: .2 + .6 * ju, x: lx + 300, y: 150 });
  F_hipoSet(R, t, { gok: 1 });
  R.kat(2, 1, .4); F_tribun(R);
  R.kat(3, 1, .7); F_taht(R);
  // oturak (P074 ile aynı yer ve aynı F_oturak): Hypatios onun üstünde dik oturur; indirilince oturak boş kalır
  const HX = lx + 34, HY = lf - 70, B = F_H.boy, CK = H_soz(st, 'cekip'), ck = H_u(st, CK, .45, E.out2), Ip = E_(st, 'indiriyor'), inu = H_u(st, Ip, .7, E.io2), in0 = H_u(st, Ip, .18, E.out2);
  F_oturak(R, { x: HX, y: HY, boy: B, f: 1, arka: .8 });
  // Hypatios: `tahttan`da bant söner ve alından aşağı düşer; `çekip`te kollarından tutulup oturaktan kalkar; `indiriyor`da korkuluğun altına indirilir (ölüm değil: iz yok)
  const dB = fT(t) - TA - .02, dus = dB > 0 ? 60 * dB + 900 * dB * dB : 0, hx = HX - 40 * ck - 70 * inu, hy = HY - 18 * ck + 250 * inu + 12 * in0;
  R.klipYol(H_P.rect(-2000, -2000, 6000, 2000 + lf + 8));
  const kh = F_hypatios(R, { x: hx, y: hy, boy: B, f: 1, otur: 'koltuk', oturak: false, egim: lerp(-.14, .12, ck) + .25 * inu, basEgim: .06 + .12 * ck + .03 * Math.sin(t * 1.1), bant: dB > 0 ? 0 : 1, bantA: lerp(1, .35, ta), bantKal: true });
  if (dB > 0 && dus < 420) { const kb = KISI.yap({ ...F_HYP, x: HX, y: HY, boy: B, f: 1, poz: 'otur', egim: -.14, basEgim: .06 }), r = B * .0625, c = Math.cos(.06), sn = Math.sin(.06), X = -.06 * r, Yb = -.56 * r;
    H_bant(R, kb.bas[0] + X * c - Yb * sn + 10 * dB, kb.bas[1] + X * sn + Yb * c + dus, r, .35, dB * 2.5); }   /* bant alından aşağı düşer (düz burma; yatay halka değil), korkuluğun ardında kaybolur */
  // iki kuzen: biri soldan, biri sağdan gölgeden çıkar (`Jüstinyen'in`), yanına yürür (`kuzeni`), `çekip`te kollarından tutar (yen ağızları onun kollarında; el yok), `indiriyor`da onunla birlikte eğilir
  // v3 (hassasiyet): `indiriyor`dan sonra iki kuzen simetrik eğilmez (ortada birleşen başlar sivri kemer, rükû/secde okunuyordu):
  // soldaki doğrulur ve aşağı bakar (gövde dik, baş eğik); sağdaki tek yen ağzıyla korkuluğa uzanır; başlar arasında boşluk kalır
  const kz = [[lx - 150, lx - 38, 0, 1], [lx + 168, lx + 104, .12, -1]].map(([x0, x1, d, f], i) => { const u = E.out2(clamp((Ku - d) / .9)), x = lerp(x0 + f * 18 * ju, x1, u) - (i ? 18 : 16) * inu, yuru = u > 0 && u < 1;
    const eg = i ? .2 * ck + .2 * inu : lerp(.2 * ck, -.03, inu), be = i ? .1 * ck + .06 * inu : .1 * ck + .34 * inu;
    const k = D_kisi(R, { ...E_ER, yas: .4, x, y: lf + (i ? 8 : 0) * inu, boy: B * .98, f, poz: yuru ? 'yuru' : 'dur', faz: H_faz(Math.abs(x - x0), B) + d * 3, go: yuru ? 1 : 0, egim: eg, basEgim: be, ruzgar: .1 * Math.sin(t + d * 9) }); return [k, f, i]; });
  if (ck > 0) for (const [k, f, i] of kz) { const [ox, oy] = k.omuz, tx = i ? lerp(kh.omuz[0] - f * B * .03, lx + 52, inu) : kh.omuz[0] - f * B * .03, ty = i ? lerp(kh.omuz[1] + B * .07, F_H.lp + 4, inu) : kh.omuz[1] + B * .07, c = i ? ck : ck * (1 - clamp(inu / .35));
    if (c <= .02) continue; const L = Math.hypot(ox - tx, oy - ty) * c, a = Math.atan2(oy - ty, ox - tx); if (L > 6) F_yen(R, tx + (ox - tx) * (1 - c), ty + (oy - ty) * (1 - c), B * .045, L, a); }
  R.klipBitir();
  E_dol(R, H_P.rect(lx - 145, 240, 120, lf - 240), 'rgb(14,10,8)', .6 * (1 - ju), 0); E_dol(R, H_P.rect(lx + 25, 240, 120, lf - 240), 'rgb(14,10,8)', .5 * (1 - ju), 0);   /* loca içinin gölgesi (çıkınca kalkar) */
  F_parapet(R, t);
  F_kum(R, t, { duman: .3, kume: { dalga: .4, sopa: .25, sopaU: 1, hedef: lx } });
  // yakın: sıkışan küme (omuz altı kadrajda), iki kenarda mızrak uçları
  R.kat(7, 1, .7); E_toz(R, 1180, 1700, 1500, 160, .4, 1, t, 1021, .78); const cx0 = 1180, sq = lerp(1, .7, sk);
  R.koyu({ l: H_K102.flatMap(({ x: x0, y: y0, s, w, h, f, ph, sopa }) => { const x = cx0 + (x0 - cx0) * sq + Math.sin(t * 2.2 + ph) * s * .2, y = lerp(y0, 1700 + (y0 - 1700) * .55, sk) - Math.max(0, Math.sin(t * 5 + ph)) * s * .3, by = y - h, hx = x + f * s * .12;
    const q = [H_P.sp([[x - w, y + s * 3], [x - w * .95, by + s * 2.6], [x - w * .55, by + s * 1.7], [x - s * .35, by + s * 1.45], [x + s * .35, by + s * 1.45], [x + w * .55, by + s * 1.7], [x + w * .95, by + s * 2.6], [x + w, y + s * 3]], true, .8), H_P.ell(hx, by + s * .6, s * .78, s * .92)];
    if (sopa != null) { const a = Math.sign(sopa) * Math.max(.4, Math.abs(sopa)), sx = x - f * w * .7, sy = by + s * 2.2, L = s * 3.6; q.push(H_P.poly([[sx - s * .12, sy], [sx + s * .12, sy], [sx + Math.sin(a) * L + s * .1, sy - Math.cos(a) * L], [sx + Math.sin(a) * L - s * .1, sy - Math.cos(a) * L]])); }
    return q; }) }, { pay: 4, payA: .55 });
  for (const [bx, sg, i] of [[650, 1, 0], [610, 1, 1], [700, 1, 2], [1710, -1, 0], [1750, -1, 1], [1660, -1, 2]]) { const a = sg * lerp(.06 + i * .03, .38 + i * .05, E.out3(clamp((fT(t) - E_(st, 'iki') - i * .05) / .45))); H_mizrak(R, bx, 2100, 770 + i * 25, a, { w: 5, uL: 44, uw: 9, pay: 4 }); }
}, { justinyenin: [990, 230, 150, 250], kuzeni: [990, 230, 240, 250], tahttan: [1175, 270, 90, 120], indiriyor: [1100, 250, 230, 230], iki: [430, 1360, 1550, 420], sikisiyor: [600, 1450, 1200, 450] },
  [[0, { x: 1120, y: 360, z: 1.6 }], ['@indiriyor+0.72', { x: 1124, y: 366, z: 1.62 }, E.lin], ['@iki-0.55', { x: 1180, y: 1640, z: 1.72 }, E.io2], [1, { x: 1180, y: 1648, z: 1.76 }, E.lin]]);

// ═══ KATLİAM: TEPEDEN (P104), kancanın motif kadrajı (P007a-b ile aynı dünya; KUMELER ve ORTA aynı) ═══
// P104 (432,63; 4,08 sn) geniş, tepeden kum; yazısız. Tek bileşik olay, üç dalga (her biri ~0,5 sn, aralar ≥ 0,6 sn): `göre`de kumun sol üçte birindeki kümeler tabanına yatar,
// `gün`de orta üçte bir, `binden`de sağ üçte bir. Her kümenin yerinde kendi siluetinin boşluğu kalır (ayrı ayrı; aralarında kum; yığın yok, kan yok). Sonra kum boş, izlerle dolu.
const H_KUM = (() => { const ek = [[535, 575, 5, 501], [725, 572, 6, 502], [915, 578, 5, 503], [1105, 571, 6, 504], [1295, 576, 5, 505], [345, 640, 5, 506], [1430, 600, 6, 507],
    [535, 812, 5, 508], [765, 808, 6, 509], [1040, 812, 5, 510], [1300, 806, 6, 511], [470, 660, 4, 512], [1300, 660, 4, 513]].map(([x, y, n, th]) => ({ ...HIPO.kume(x, y, n, 9.2, th), x }));
  return [...KUMELER, { ...ORTA, x: 900 }, ...ek]; })();
// tribün kalabalığı (HIPO.tepe 'dolu' ile aynı üretim; v2: katliamda tribünler de dalgalarla ize döner, arena öbekleri tek başına kalmaz)
const H_TRIB = (() => { const g = HIPO.G, kx = g.cx + 60, fig = [];
  for (let k = 0; k < 6; k++) for (const yan of ['arka', 'kavis', 'on']) for (const F of figurSirasi(HIPO.siraPts(k, yan, g), 7 * (yan === 'on' ? 1.15 + k * .06 : 1 - k * .03), 100 + k * 7 + (yan === 'arka' ? 0 : yan === 'on' ? 50 : 90), { sik: 2.0 + ((k * 7 + 3) % 4) * .3, yj: 1.1, bas: true, bosluk: .26, kol: .05 })) { if (yan === 'arka' && Math.abs(F.x - kx) < 90) continue; fig.push(F); }
  return fig; })();
function H_tribunTepe(R, t, w) { const g = HIPO.G; R.kat(3, 1, .5);
  H_TRIB.forEach((F, i) => { const dl = F.x < 700 ? 0 : F.x < 1110 ? 1 : 2, u = clamp((fT(t) - w[dl] - (i % 9) * .01) / .46);
    if (u <= 0) { R.ton(F.P, .2, 1, { kenar: false }); return; }
    H_cukur(R, [F.P], E.out2(clamp(u * 1.4)), .4, 1.2); if (u < 1) { const sy = 1 - E.io2(u); R.ton(yolMat(F.P, new DOMMatrix([1, 0, 0, sy, 0, F.y - F.y * sy])), .2, 1, { kenar: false }); } });
  for (let k = 0; k < 6; k++) for (const yan of ['arka', 'kavis', 'on']) { const pts = HIPO.siraPts(k, yan, g), rr = rng(300 + k * 3 + yan.length), parca = []; let cur = []; const dense = [];   /* basamak kenarları (HIPO.tepe ile aynı) */
    for (let i = 0; i < pts.length - 1; i++) { const [x0, y0] = pts[i], [x1, y1] = pts[i + 1], n = Math.max(1, Math.round(Math.hypot(x1 - x0, y1 - y0) / 40)); for (let j = 0; j < n; j++) dense.push([lerp(x0, x1, j / n), lerp(y0, y1, j / n)]); } dense.push(pts[pts.length - 1]);
    for (const [x, y] of dense) { if (rr() < .09 && cur.length > 2) { parca.push(cur); cur = []; continue; } cur.push([x, y + 3 + (rr() - .5) * 3]); } if (cur.length > 1) parca.push(cur);
    for (const c of parca) { R.cizgi(H_P.poly(c.map(([x, y]) => [x, y + 2]), false), 5.5, .2, .75); R.cizgi(H_P.poly(c.map(([x, y]) => [x, y - 2]), false), 2, .82, .7); } } }
pf('P104', (R, st) => { const t = st.t, w = ['gore', 'gun', 'binden'].map(a => E_(st, a));
  R.havuz(760, 420, 1100, { kar: .38, isi: .1, renk: '255,226,180' }); R.kenarIsik({ katlar: [2, 4, 6], d: 3, r: 1400, a: .6, x: 300, y: -300 });
  HIPO.tepe(R, t, { tribun: 'yok', p1: true }); H_tribunTepe(R, t, w);
  H_KUM.forEach((K, i) => { const dl = K.x < 700 ? 0 : K.x < 1110 ? 1 : 2, u = clamp((fT(t) - w[dl] - ((i * 37) % 7) * .012) / .46); KAGIT.yat(R, K.paths, K.taban, u, { izKat: 1, ustKat: 4, vIz: H_IZV, izCizgi: .2 }); if (u > 0) { R.kat(1, 1, 0); H_cukur(R, K.paths, E.out2(clamp(u * 1.4)), H_IZV, 2.5); } });   /* iz: koyu çöküntü (yatan kâğıt kat 4'te üstünde kalır) */
  R.kat(5, 1, 0); HIPO.kumTozu(R, t * .5, 420, 800, .25);
}, { gore: [180, 330, 560, 520], gun: [700, 330, 520, 520], binden: [1180, 330, 620, 520] },
  [[0, { x: 900, y: 570, z: .98 }], [1, { x: 900, y: 596, z: 1.05 }, E.lin]]);

// ═══ KUM DÜZEYİ (P105 + P106) ═══
// P105 (436,71; 7,54 sn) orta → ayrıntı: aynı eksen, bir kademe aşağıda, kum düzeyi: izlerle dolu boş kum (izler yere yatık: kümelerin siluet boşlukları perspektifte basık), son toz şeridi akıyor.
// (kaynaklar: çapa atıldı) sol üst çeyrekte izlerden uzak tek fiş yapışır: üç sayı tek satırda, kaynak adsız; `sayım`da kumdan bir toz şeridi fişin alt kenarına dek akar (fiş okunur kalır);
// fiş plan sonunda kalkar. H10'dan sonraki sessizlikte kamera tek ize iter (P106: kayıt yok): `cesarete`de izin üstüne yandan pencerenin dikdörtgen ışığı düşer, sonra çekilir; yalnız iz kalır
const H_KD = { zy: 430 };
const H_IZLER = (() => { const r = rng(105), out = [], sat = [[600, 8, [960, 1380, 1760], 5], [720, 10.5, [180, 760, 1560], 6], [900, 14, [380, 1180, 1700], 7], [1040, 17, [-60, 760], 7]];   /* az iz, seyrek (kamera tek ize iter) */
  for (const [y, s, xs, n] of sat) for (const x0 of xs) { const x = x0 + (r() - .5) * 60, yy = y + (r() - .5) * 14, K = HIPO.kume(x, yy, n + Math.floor(r() * 3), s, 700 + out.length), c = .72 + (yy - H_KD.zy) / 620 * .2; out.push({ paths: H_bas(K.paths, K.taban[1], c), x, y: yy, s }); }
  return out; })();
const H_HEDEF = H_IZLER.find(z => Math.abs(z.x - 1180) < 60 && Math.abs(z.y - 900) < 20) || H_IZLER[0];
pf('P105', (R, st) => { const t = st.t, lt = fT(t) - st.at, KY = H_soz(st, 'kaynaklar') - .05, ky = H_u(st, KY, .3), S = fT(t) - E_(st, 'sayim'), C = fT(t) - E_(st, 'cesarete'), fk = H_u(st, st.at + 4.55, .45, E.in2), { zy } = H_KD;
  R.havuz(900, 520, 1500, { kar: .34, isi: .1, renk: '255,228,186' });
  HIPO.kumDuzey(R, t, { zy, tribun: 'soluk', p1: true });
  // izler (perspektifte basık siluet boşlukları; uzakta ince kontur)
  R.kat(2, 1, 0); for (const z of H_IZLER) H_cukur(R, z.paths, 1, H_IZV, Math.max(1.2, z.s * .22));
  HIPO.kumTozu(R, t * .7, zy + 40, 1080, .4);
  // tek fiş (sol üst çeyrek, izlerden uzak): yapışır; `sayım`da toz şeridi alt kenarına akar; sonunda sola kayıp çıkar
  if (ky > 0 && fk < 1) { R.kat(3, 1, .6); const sc = lerp(1.16, 1, ky), cx = 560 - 1500 * fk * fk, cy = 556, fw = 600 * sc, fh = 118 * sc, a = -.025;
    const c = Math.cos(a), s = Math.sin(a), Q = [[-fw / 2, -fh / 2], [fw / 2, -fh / 2], [fw / 2, fh / 2], [-fw / 2, fh / 2]].map(([u, v]) => [cx + u * c - v * s, cy + u * s + v * c]);
    R.ton(H_P.poly(Q), .9, clamp(ky * 3), { kw: 4 }); R.yazi('30.000+  ·  35.000  ·  50.000', cx, cy + 4, 70 * sc, .14, { font: `400 ${Math.round(70 * sc)}px "Bebas Neue"`, rot: a, a: clamp(ky * 3) }); }
  if (S > 0 && fk < 1) { R.kat(3, 1, 0); const u = E.out3(clamp(S / .7)), hx = lerp(1150, 520, u); for (let k = 0; k < 4; k++) { const y = 626 + k * 7, xb = hx + k * 30; R.cizgi(H_P.poly([[xb, y], [Math.min(1400, xb + 380 + k * 60), y + 10 + k * 3]], false), 6 - k, .92, .95 * (1 - clamp((S - 1.6) / .8))); } }
  // `cesarete`de pencerenin dikdörtgen ışığı izin üstüne düşer (yandan), sonra çekilir
  if (C > 0) { const gi = E.out3(clamp(C / .3)), ci = E.in2(clamp((C - .8) / .4)), off = 300 * (1 - gi) + 380 * ci, { x, y } = H_HEDEF;
    if (gi > 0 && ci < 1) E_dol(R, H_P.poly([[x - 70 + off, y - 50], [x + 140 + off, y - 50], [x + 110 + off, y + 26], [x - 100 + off, y + 26]]), 'rgba(255,232,186,.5)', 1 - ci * .3, 0); }
}, { sayim: [280, 540, 900, 160], cesarete: [H_HEDEF.x - 150, H_HEDEF.y - 80, 400, 160] },
  [[0, { x: 960, y: 620, z: 1.02 }], [.57, { x: 975, y: 632, z: 1.08 }, E.lin], ['@cesarete-0.55', { x: H_HEDEF.x, y: H_HEDEF.y - 12, z: 3.3 }, E.io2], [1, { x: H_HEDEF.x + 4, y: H_HEDEF.y - 10, z: 3.42 }, E.lin]]);

// ═══ ŞEHRİN HARİTASI (P107) ═══
// P107 (444,25; 4,86 sn) geniş: şehrin kâğıt haritası arkada soluk (kara surları, Haliç, Hipodrom, mahalle dokusu); önde alt yarıda uzun kalabalık şeridi (düzensiz, başlar farklı yönlere).
// `bakıyorum`da şerit harita boyunca soldan sağa uzar ve bütün şehri kat eder (~1,0 sn); `onda`da şeritteki her onuncu figür yatar (tek dalga), yerinde taban izi kalır.
// H11'den sonraki 1,2 sn sessizlikte yalnız çok yavaş kamera ve kum tozu: hareket en aza iner ama donmaz.
const H_SERIT = figurSirasi([[-120, 842], [2040, 842]], 14.5, 4407, { sik: 2.7, yj: 1.8 });
// v2: yarımadanın ucu doğuya (sağa); kara (koyu) ile su (açık) tonla ayrı; kara surları kalın ve kuleli bant, sur ötesinde de kara sürer (direk + bez okunmasın)
const H_HARITA = { kara: [[90, 50], [1640, 50], [1615, 190], [1650, 300], [1655, 395], [1540, 470], [1260, 545], [960, 600], [700, 640], [420, 680], [90, 700]],
  halic: [[1660, 225], [1480, 205], [1200, 178], [930, 168], [740, 182], [640, 202], [740, 222], [960, 238], [1240, 272], [1470, 300], [1660, 318]],
  sehir: [[630, 210], [740, 222], [960, 238], [1240, 272], [1470, 300], [1650, 318], [1655, 395], [1540, 470], [1260, 545], [960, 600], [700, 640], [575, 652], [585, 480], [600, 330]],
  asya: [[1745, 50], [1830, 50], [1830, 740], [1560, 740], [1600, 680], [1700, 610], [1720, 520], [1770, 450], [1740, 360], [1760, 260], [1720, 160], [1760, 100]],   /* Asya yakası (Üsküdar–Kadıköy): geniş, girintili kıyı (ince dikey şerit direk okunuyordu) */
  sur: [[630, 206], [600, 330], [585, 480], [572, 655]] };
function H_harita(R) { const M = H_HARITA;
  R.kat(0, .5, 0); R.ton(H_P.rect(-800, -600, 3600, 2400), .86, 1, { kenar: false });
  R.ton(H_P.rect(90, 50, 1740, 690), .88, 1, { kw: 4 });   // su (Marmara, Haliç, Boğaz)
  { const r = rng(107); for (let i = 0; i < 90; i++) { const x = 120 + r() * 1680, y = 70 + r() * 650; R.cizgi(H_P.sp([[x, y], [x + 14, y - 4], [x + 28, y]], false, .8), 1.6, .66, .55); } }
  R.ton(H_P.sp(M.kara, true, .35), .6, 1, { kw: 4 }); R.ton(H_P.sp(M.asya, true, .35), .6, 1, { kw: 4 });   // Avrupa yakası (Trakya + Galata + yarımada), Asya yakası
  R.ton(H_P.sp(M.halic, true, .5), .88, 1, { kw: 3 }); { const r = rng(117); for (let i = 0; i < 14; i++) { const x = 760 + r() * 860, y = 205 + r() * 50 + (x - 760) * .06; R.cizgi(H_P.sp([[x, y], [x + 12, y - 3], [x + 24, y]], false, .8), 1.4, .66, .5); } }   // Haliç
  const sehir = H_P.sp(M.sehir, true, .3); R.ton(sehir, .52, 1, { kenar: false });
  R.klipYol(sehir); { const r = rng(207); for (let i = 0; i < 300; i++) { const x = 600 + r() * 1060, y = 200 + r() * 450, w = 10 + r() * 20, h = 8 + r() * 12; R.ton(H_P.rect(x, y, w, h), .4 + r() * .08, .9, { kenar: false }); } } R.klipBitir();   // mahalle dokusu (sur içinde)
  // kara surları: kalın bant + kuleler (Haliç'ten Marmara'ya)
  R.cizgi(H_P.sp(M.sur, false, .6), 26, .3, 1); R.cizgi(H_P.sp(M.sur, false, .6), 10, .44, 1);
  for (let i = 0; i < 9; i++) { const u = i / 8, k = Math.min(2, Math.floor(u * 3)), v = u * 3 - k, [x0, y0] = M.sur[k], [x1, y1] = M.sur[k + 1], x = lerp(x0, x1, v), y = lerp(y0, y1, v); R.ton(H_P.rect(x - 19, y - 14, 38, 28), .28, 1, { kw: 2 }); }
  // Hipodrom (doğu ucunda, Marmara yakasında küçük U) ve tek kubbe yok (simge riski)
  R.ton(H_P.P(q => { q.moveTo(1230, 440); q.lineTo(1340, 440); q.arc(1340, 462, 22, -Math.PI / 2, Math.PI / 2); q.lineTo(1230, 484); q.closePath(); }), .66, 1, { kw: 2 }); R.ton(H_P.rect(1248, 459, 84, 6), .48, 1, { kenar: false });
  R.sis(.08, '236,226,204');
}
// künye şeridi (P105'teki tek fiş; P107'nin sol üstünde kalır, "bu sayıya" denirken sayı ekranda)
function H_fis(R, cx, cy, sc = 1, a = 1, rot = -.025) { const fw = 600 * sc, fh = 118 * sc, c = Math.cos(rot), s = Math.sin(rot), Q = [[-fw / 2, -fh / 2], [fw / 2, -fh / 2], [fw / 2, fh / 2], [-fw / 2, fh / 2]].map(([u, v]) => [cx + u * c - v * s, cy + u * s + v * c]);
  R.ton(H_P.poly(Q), .9, a, { kw: 4 }); R.yazi('30.000+  ·  35.000  ·  50.000', cx, cy + 4 * sc, 70 * sc, .14, { font: `400 ${Math.round(70 * sc)}px "Bebas Neue"`, rot, a }); }
pf('P107', (R, st) => { const t = st.t, bk = clamp((fT(t) - E_(st, 'bakiyorum')) / 1.0), O = E_(st, 'onda');
  R.palet('krem'); R.havuz(960, 480, 1400, { kar: .26, isi: .08, renk: '255,232,196' });
  H_harita(R); R.kat(1, 1, .5); H_fis(R, 420, 120, .78);
  const xs = lerp(-140, 2060, E.out2(bk)); R.kat(3, 1, .6);
  H_SERIT.forEach((F, i) => { if (F.x > xs) return; const u = i % 10 === 6 ? clamp((fT(t) - O + .04) / .5) : 0;
    if (u > 0) KAGIT.yat(R, [F.P], [F.x, F.y], u, { izTaban: true, iz: HIPO.tabanIz(F.x, F.y - 3, F.w * 1.05, 8, i), izKat: 2, ustKat: 3, vIz: .7, yan: .15 }); else { R.kat(3, 1, .6); R.koyu(F.P, { pay: 2, payA: .4 }); } });
  R.kat(5, 1, 0); HIPO.kumTozu(R, t * .3, 760, 860, .18);
}, { bakiyorum: [0, 700, 1920, 180], onda: [0, 700, 1920, 180] },
  [[0, { x: 960, y: 540, z: 1.0 }], [1, { x: 962, y: 552, z: 1.035 }, E.lin]]);

// ═══ RIHTIM (P108) ═══
// P108 (449,11; 5,18 sn) orta: soluk sabah, denize açılan saray rıhtımı; Hypatios ve kardeşi yan yana ayakta (bant P102'de düştü: alında yok).
// `Hypatios`ta bir dalga rıhtım taşına vurur, köpük kalkar; `öldürülüyor`da iki siluet tabanına yatar (yandan tek figür: taban izi); `atılıyor`da iki düz kâğıt parça taşın
// kenarından denize kayar, dalga üstünü kapatır. Beden ayrıntısı yok.
const H_RH = { ey: 700, hz: 430 };
const H_IKI = [{ x: 900, y: 812, boy: 430, f: 1, yas: .8 }, { x: 1130, y: 820, boy: 418, f: -1, yas: .72 }];   /* v2: bütün eylem y ≤ 840 (altyazı bandının üstü) */
pf('P108', (R, st) => { const t = st.t, lt = fT(t) - st.at, H = fT(t) - E_(st, 'hypatios'), ol = clamp((fT(t) - E_(st, 'olduruluyor')) / .5), A = fT(t) - E_(st, 'atiliyor'), Dz = fT(t) - E_(st, 'denize'), hy = ey(st, 'hypatios', .5, E.out2), { ey: ky, hz } = H_RH;
  R.palet('krem'); R.havuz(1100, 300, 1500, { kar: .28, isi: .06, renk: '246,236,214' });
  R.kat(0, .3, 0); R.tonGrad(H_P.rect(-1200, -800, 4400, 1300), .8, .9, -100, hz); R.ton(H_P.rect(-1200, hz - 40, 4400, 50), .7, .6, { kenar: false });   // soluk sabah, ufukta pus
  R.kat(1, .6, 0); R.ton(H_P.rect(-1200, hz, 4400, ky - hz + 40), .56, 1, { kenar: false });
  for (let k = 0; k < 14; k++) { const yy = hz + 14 + k * k * 1.6 + k * 4, ph = t * (.6 + k * .05) + k; R.cizgi(H_P.sp(Array.from({ length: 30 }, (_, j) => [-1200 + j * 150, yy + Math.sin(j * 1.3 + ph) * (2 + k * .35)]), false, .8), 1.2 + k * .12, .72, .5); }   // dalga kıpırtısı
  // saray duvarı (sol, kemerli) ve rıhtım taşı
  R.kat(2, .85, .4); R.ton(H_P.P(q => { q.rect(-700, 120, 1100, ky - 100); H_kemerDelik(q, 60, ky + 20, 260, 330); }), .46, 1, { kw: 4 });
  R.kat(3, 1, .3); R.ton(H_P.rect(-1200, ky, 4400, 700), .66, 1, { kw: 3 }); R.ton(H_P.rect(-1200, ky - 4, 4400, 14), .5, 1, { kenar: false });
  for (let k = 1; k < 6; k++) R.cizgi(H_P.poly([[-1200, ky + k * k * 9 + k * 18], [3200, ky + k * k * 9 + k * 18]], false), 1.5, .54, .5); for (let i = -14; i < 22; i++) R.cizgi(H_P.poly([[960 + i * 120, ky], [960 + i * 300, 1400]], false), 1.5, .54, .4);
  // dalga vuruşu (köpük): `Hypatios`ta ve `atılıyor`dan sonra
  const kopuk = (d, x0, x1, tohum, h0 = 140) => { if (d <= 0 || d > 1.6) return; const r = rng(tohum); for (let k = 0; k < 3; k++) { const cx = lerp(x0, x1, (k + .5) / 3) + (r() - .5) * 120, hh = h0 * (.7 + r() * .5) * Math.sin(Math.PI * clamp(d / 1.4)), a = 1 - clamp((d - .7) / .9);
      if (hh < 2) continue; const pts = []; for (let j = 0; j <= 12; j++) { const u = j / 12, rr = .85 + .15 * Math.sin(j * 1.3 + k); pts.push([cx + (u - .5) * 300 * (1 + .3 * d), ky + 8 - hh * Math.pow(Math.sin(Math.PI * u), .45) * rr * .7]); }
      R.ton(H_P.sp(pts, true, .8), .93, .9 * a, { kenar: false }); for (let i = 0; i < 6; i++) R.ton(H_P.ell(cx + (r() - .5) * 220, ky - hh * (.6 + r() * .6) - d * 30, 6 + r() * 8, 5 + r() * 6), .94, .8 * a, { kenar: false }); } };   /* sıçrama: dalga kenara vurur, düzensiz köpük kalkar ve iner */
  R.kat(3, 1, 0); kopuk(Dz * 1.9, 560, 1500, 108, 200);   /* v2: sıçrama yalnız `denize`de (önceden `Hypatios`ta başlayıp `öldürülüyor`a taşıyordu) */
  // iki figür: `Hypatios`ta duvarın gölgesinden yarım adım ışığa; `öldürülüyor`da yatar (KAGIT.yat dili: kâğıt tabanına yatar, taşta taban izi kalır;
  // v2: yatan kâğıt yerde siluet olarak kalır, baş ve omuz konturu seçilir); `atılıyor`da dalga rıhtımın üstüne yayılır, çekilince yalnız izler kalır
  const sel = clamp((Dz - .02) / .25), cek = clamp((Dz - .27) / .45),   /* v3: `denize`de örter, 0,45 sn'de çekilir; izler kesmeden önce ≥ 0,8 sn sakin */ selY = ky + 4 + (Math.max(...H_IKI.map(o => o.y)) + 30 - ky) * E.out2(sel) * (1 - E.in2(cek));
  H_IKI.forEach(({ x: x0, y, boy, f, yas }, i) => { const x = x0 + f * 22 * hy, iz = HIPO.tabanIz(x + f * 6, y + 2, boy * .13, 12, 31 + i);
    if (ol <= 0) { R.kat(4, 1, .7); F_hypatios(R, { x, y, boy, f, yas, poz: hy > 0 && hy < 1 ? 'yuru' : 'dur', go: hy > 0 && hy < 1 ? 1 : 0, faz: hy * .5, isik: lerp(.4, 1, hy), ruzgar: .12 * Math.sin(t * 1.2 + i), basEgim: .04 * Math.sin(t * .7 + i * 2) }); return; }
    const K = KISI.yap({ ...F_HYP, x, y, boy, f, yas }), k = E.io2(ol), M = new DOMMatrix().translate(x, y).scale(1, lerp(1, .7, k)).rotate(-f * 88 * k).translate(-x, -y);
    R.kat(3, 1, 0); R.ton(iz, .54, E.out2(clamp(ol * 1.4)), { kw: 2 });   /* taban izi (taştan koyu) */
    if (Dz < .2) { R.kat(4, 1, 0); R.koyu({ l: K.koyu.l.map(q => yolMat(q, M)) }, { pay: 3, payA: .55 }); } });   /* yatan siluet; dalga üstünü örtünce kalkar (süzülme ve gölge yok) */
  // rıhtıma yayılan dalga (opak köpük örtüsü): `atılıyor`da kenardan yayılır, çekilir
  if (sel > 0 && cek < 1) { R.kat(5, 1, 0); const pts = []; for (let j = 0; j <= 24; j++) { const u = j / 24, xx = lerp(300, 1700, u); pts.push([xx, selY + Math.sin(u * 17 + t * 3) * 10 - Math.sin(Math.PI * u) * 20]); }
    R.ton(H_P.sp([[300, ky - 6], [1700, ky - 6], ...pts.reverse()], true, .6), .9, .95, { kenar: false }); R.cizgi(H_P.sp(pts, false, .7), 4, .96, .9); }
}, { hypatios: [780, 380, 460, 450], olduruluyor: [440, 380, 1140, 460], denize: [560, 520, 940, 200] },   /* `atılıyor` çapası `denize`ye birleşti (0,4 sn arayla iki eylem sıkışıyordu): sıçrama ve rıhtıma yayılan dalga tek olay */
  [[0, { x: 960, y: 560, z: 1.0 }], [1, { x: 966, y: 572, z: 1.06 }, E.lin]]);
