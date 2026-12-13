// sahne_d.js: D. Jüstinyen (P030-P044, film 115,01-184,70 sn). pf() API (ortak.js); süre, ölçek ve çapalar zaman/film.js'ten.
// Bütün üst düzey adlar D_ önekli (kanca/sahne.js, ortak.js, sahne_b.js, sahne_c.js küreselleriyle çakışmasın).
// Sabitler (cekim.md): 1 tempo, 2 VURGU (mor yalnız Theodora; kurdele P043 `taç`a dek), 3 kit (yüz yok, el yok), 4 ölüm dili (yatma, KAGIT.yat), 5 [K: Gizli] = belge zemini + kodeks kenarı, 7 hassasiyet.
'use strict';
// ── D_ yardımcıları (ortak dosyaya öneri: raporda) ──
// üst tuvale (siyah kâğıdın ÜSTÜNE) tek renk parça: bant, taş, tablion, manto; R.ton siyah kâğıdın altında kalıyordu
const D_ust = (R, P, css, a = 1) => { if (a <= 0.003) return; const e = R.VURGU; R.VURGU = css; R.vurgu(P, clamp(a)); R.VURGU = e; };
// diadem bandı (ortak kural v8): alın hattında okre bant; saydamlık gerekirse okre tonunda düz dolgu; kal: bant biraz kalın (iki kez, ±2 px)
function D_okre(R, P, a = 1, kal = false) { const Ps = kal ? [yolMat(P, new DOMMatrix().translate(0, -2)), yolMat(P, new DOMMatrix().translate(0, 2)), P] : [P]; for (const q of Ps) { if (a >= .99) R.okre(q); else D_ust(R, q, 'rgb(172,136,76)', a); } }
const D_mix = (a, b, u) => `rgb(${a.map((x, i) => Math.round(lerp(x, b[i], clamp(u)))).join(',')})`;
const D_MK = [40, 32, 27], D_YARI = [92, 50, 110], D_TAM = [124, 58, 150];   // kısa sahne mantosu (koyu, doygunluksuz) → VURGU yarı → tam
// Theodora (genç, sahne yılları: kısa koyu manto; m.man manto rengi; m.bant baştaki bant tonu; m.tas taş rengi; m.yaka inci görünürlüğü; m.kurd kurdele görünürlüğü)
function D_theo(R, o, m = {}) {
  const bant = m.bant != null, k = KISI.yap({ ...THEO, yas: .32, ...o, imza: 'manto', sapka: bant ? 'tac532' : null, yaka: (m.yaka || 0) > .02 });
  R.koyu(k.koyu, { renk: m.koyu, payA: m.payA }); if (k.ic.l.length) R.ic(k.ic, Math.max(1.6, k.boy * .0042));
  const vl = k.vurgu.l, tas = bant ? vl[0] : null;
  D_ust(R, { l: tas ? vl.slice(1) : vl }, m.man || D_mix(D_MK, D_MK, 0), m.a ?? 1);
  if (k.ic2.l.length) { const e = R.IC_RENK; R.IC_RENK = m.icRenk || 'rgba(170,146,112,.42)'; R.ic(k.ic2, Math.max(1.4, k.boy * .0036)); R.IC_RENK = e; }
  if ((m.yaka || 0) > .02) { if (m.yaka > .5 && k.ust.l.length) R.ustKoyu(k.ust); const pl = k.ustAcik.l.slice(bant ? 1 : 0); D_ust(R, { l: [pl[1], pl[3], pl[5]].filter(Boolean) }, m.man, m.yaka); }
  if (bant) { D_okre(R, k.ustAcik.l[0], m.bantA ?? 1); if (tas) D_ust(R, tas, m.tas || V_TAM, m.tasA ?? 1); }
  if ((m.kurd ?? 1) > 0) { const [bx, by] = k.bas, r = Math.max(k.boy * .066, 9), f = o.f || 1, P = YOL;   // kurdele (Sabit 2 istisnası): eklenti.js kurdele() ile aynı biçim, görünürlük parametreli (taçta söner)
    D_ust(R, { l: [P.ell(bx - f * r * 1.02, by - r * .5, r * .34, r * .22, f * .5), P.ell(bx - f * r * 1.22, by - r * .2, r * .24, r * .14, f * 1.1), P.ell(bx - f * r * .84, by - r * .72, r * .2, r * .13, -f * .4)] }, V_KURDELE, m.kurd ?? 1); }
  return k; }
// mor taşımayan kişi (erkek ya da imparatoriçe Euphemia): R.kisi taç taşını VURGU ile boyuyordu (mor yalnız Theodora). m.bant bant tonu, m.tas taş tonu (koyu)
function D_kisi(R, o, m = {}) { const k = KISI.yap(o); R.koyu(k.koyu, { renk: m.renk, payA: m.payA, pay: m.pay }); if (k.ic.l.length) R.ic(k.ic, Math.max(1.4, k.boy * .004));
  if (o.sapka === 'tac532') { D_okre(R, k.ustAcik.l[0], m.bantA ?? 1, m.kal ?? k.boy < 320); if (k.vurgu.l[0]) D_ust(R, k.vurgu.l[0], R.renk(m.tas ?? .14), m.tasA ?? 1); }   // ortak kural v8: okre bant alın hattında, taş koyu
  return k; }
// Jüstinyen: neredeyse nötr koyu chlamys + yanda yamuk tablion (üst tuvalde: siyah kâğıdın altında kalmasın). m.bant bant tonu, m.isik tablionun ışığı, m.tabK tablion boyu (delikanlıda küçük)
function D_just(R, o, m = {}) { const k = D_kisi(R, { ...JUST, ...o }, { renk: 'rgb(33,30,29)', bant: .42, tas: .2, ...m });
  const f = o.f || 1, S = k.boy, otur = o.poz === 'otur', x = o.x - f * S * .015, y = o.y - S * (otur ? .36 : .44), q = m.tabK ?? 1;
  D_ust(R, YOL.poly([[x, y], [x + f * S * .07 * q, y + S * .01 * q], [x + f * S * .065 * q, y + S * .1 * q], [x + f * S * .005, y + S * .085 * q]]), R.renk(lerp(.4, .6, m.isik || 0)));
  return k; }
// tek kanatlı kapı (sinama2 prototipi): orta dikiş yok; acik 0..1 kanat menteşeden döner (sol kenar menteşe)
function D_kapi(R, x, y, w, h, acik = 0, v = .44, ic = .12) { R.ton(YOL.P(q => { q.moveTo(x - 24, y - h - 24); q.lineTo(x + w + 24, y - h - 24); q.lineTo(x + w + 24, y); q.lineTo(x - 24, y); q.closePath(); q.moveTo(x, y - h); q.lineTo(x, y); q.lineTo(x + w, y); q.lineTo(x + w, y - h); q.closePath(); }), .24, 1, { kw: 3 }); if (ic != null) R.ton(YOL.rect(x, y - h, w, h), ic, 1, { kenar: false });   // kasa: ortası delik (ardındaki salon görünsün)
  const ww = w * (1 - .82 * acik); R.ton(YOL.poly([[x, y - h], [x + ww, y - h + h * .04 * acik], [x + ww, y - h * .04 * acik], [x, y]]), v, 1, { kw: 3 }); return ww; }
// kısa yatay sürgü (kanat yüzünde; kenarı ve kasa aralığını geçmez)
const D_surgu = (R, x, y, w, a = 0, v = .2) => { const c = Math.cos(a), sn = Math.sin(a), P = (u, d) => [x + u * c - d * sn, y + u * sn + d * c];
  R.ton(YOL.poly([P(0, 0), P(w, 0), P(w, 16), P(0, 16)]), v, 1, { kw: 2 });
  for (const u of [4, w - 10]) R.ton(YOL.poly([P(u, -3), P(u + 6, -3), P(u + 6, 19), P(u, 19)]), .3, 1, { kw: 1.5 }); };   /* yuva: ince, alçak kelepçe (iri blok halter okunuyordu) */   /* merkez (Neon v4): sürgü kasaya bağlı, iki ucunda yuva (kanat ortasında serbest çubuk eksi işareti okunuyordu) */
// yamuk tablion kalıbı ve perde saçağı kalıbı (kapı kanadına yapıştırılan kesikler); u yapışma (0..1: büyükten oturur)
function D_tablionK(R, cx, cy, s, u, v = .6) { if (u <= 0) return; const sc = lerp(1.25, 1, E.out2(u)), q = [[-60, -62], [60, -52], [52, 62], [-52, 52]].map(([a, b]) => [cx + a * s * sc, cy + b * s * sc]); R.ton(YOL.poly(q), v, clamp(u * 3), { kw: 2 });
  for (let i = 0; i < 3; i++) R.cizgi(YOL.poly([[cx - 40 * s, cy - 30 * s + i * 30 * s], [cx + 38 * s, cy - 22 * s + i * 30 * s]], false), 2, v - .2, .5 * clamp(u * 3)); }
function D_sacak(R, cx, cy, s, u, dus = 0, v = .3) { if (u <= 0) return; const sc = lerp(1.25, 1, E.out2(u)), dy = dus * dus * 520, rt = dus * .5, X = (a, b) => [cx + (a * Math.cos(rt) - b * Math.sin(rt)) * s * sc, cy + dy + (a * Math.sin(rt) + b * Math.cos(rt)) * s * sc], A = clamp(u * 3);
  R.ton(YOL.poly([X(-100, -16), X(100, -16), X(100, 8), X(-100, 8)]), v, A, { kw: 2 });   // perde saçağı: üst bant + üç kavisli sarkma (drape) + kısa püsküller
  for (let i = 0; i < 3; i++) { const q = []; for (let j = 0; j <= 10; j++) { const a = -100 + i * 66.7 + j * 6.67; q.push(X(a, 8 + Math.sin(j / 10 * Math.PI) * 34)); } for (let j = 10; j >= 0; j--) q.push(X(-100 + i * 66.7 + j * 6.67, 8)); R.ton(YOL.poly(q), v + .08, A, { kw: 2 }); }
  for (let i = 0; i < 4; i++) { const c = X(-100 + i * 66.7, 20); R.ton(YOL.ell(c[0], c[1], 6 * s, 14 * s, rt), v - .06, A, { kenar: false }); } }
// kodeks sayfası (Sabit 5: [K: Gizli]): belge zemini; çerçeve D_kodeks ile en üstte
function D_sayfa(R, o = {}) { R.palet('krem'); R.kat(0, o.p ?? .9, 0); SAYFA.zemin(R, -200, -200, 2320, 1480, 1, { v: o.v ?? .84, tohum: o.tohum || 7 }); }
function D_kodeks(R, t, o = {}) { R.kat(7, 1, .9); SAYFA.masa(R, o.x ?? 60, o.y ?? 36, o.w ?? 1800, o.h ?? 1008, .2); SAYFA.kodeksKenar(R, o.x ?? 60, o.y ?? 36, o.h ?? 1008, t, { w: 150, tohum: o.tohum || 12 }); }
// kâğıt kesiği "yapıştırılır": u (0..1) büyükten oturur
const D_yap = u => lerp(1.18, 1, E.out2(clamp(u)));
// bohça (koyu, dürülmüş örtü + peksimet bohçası; sırtta, baş hizasının altında: açık bohça yok)
function D_bohca(R, x, y, s, a = 0) { R.ton(YOL.ell(x, y, s * .5, s * .22, a), .3, 1, { kw: 3 }); R.ton(YOL.ell(x + s * .18 * Math.cos(a), y - s * .2, s * .26, s * .18, a), .36, 1, { kw: 3 }); R.cizgi(YOL.sp([[x - s * .3, y - s * .05], [x, y + s * .06], [x + s * .3, y - s * .02]], false, .8), 3, .18, .8); }
// düz yüzlü yuvarlak kalkan (halka tarama ve hilal yok; açık bordür: kara disk okunmasın)
function D_kalkan(R, x, y, r) { R.koyu(YOL.ell(x, y, r, r), { payA: .7 }); R.ton(YOL.ell(x, y, r * .86, r * .86), .5, 1, { kenar: false }); D_ust(R, YOL.ell(x, y, r * .86, r * .86), R.renk(.5)); D_ust(R, YOL.ell(x - r * .3, y - r * .3, r * .26, r * .18, -.6), R.renk(.82)); }   // okunur: koyu kenar + orta tonlu düz yüz + parıltı (her iki zeminde disk)
// muhafız miğferi (sorguçsuz, alçak kubbe + kısa ense siperi; tüy yok: Belisarius'tan ayrı)
function D_migfer(R, x, y, r) { R.koyu(YOL.P(q => { q.moveTo(x - r * 1.05, y + r * .15); q.lineTo(x - r * 1.05, y - r * .1); q.ellipse(x, y - r * .1, r * 1.05, r * .9, 0, Math.PI, 0); q.lineTo(x + r * 1.05, y + r * .15); q.lineTo(x + r * .6, y + r * .12); q.lineTo(x - r * .4, y + r * .5); q.lineTo(x - r * .9, y + r * .45); q.closePath(); }), { pay: 3, payA: .6 });
  R.ic(YOL.sp([[x - r * .9, y - r * .05], [x, y - r * .12], [x + r * .95, y - r * .05]], false, .8), 2); }
// boş tahtın (düz tepeli) gölge yolu: duvara düşer
const D_tahtGolge = (x, y, s) => ({ l: [YOL.rect(x - 105 * s, y - 540 * s, 210 * s, 330 * s), YOL.rect(x - 120 * s, y - 552 * s, 240 * s, 24 * s), YOL.rect(x - 160 * s, y - 230 * s, 320 * s, 60 * s), YOL.rect(x - 160 * s, y - 330 * s, 34 * s, 110 * s), YOL.rect(x + 126 * s, y - 330 * s, 34 * s, 110 * s), YOL.rect(x - 140 * s, y - 175 * s, 30 * s, 135 * s), YOL.rect(x + 110 * s, y - 175 * s, 30 * s, 135 * s), YOL.rect(x - 190 * s, y - 42 * s, 380 * s, 42 * s)] });   // düz tepeli arkalık, kolçak, oturak, ayak taburesi
function D_golge(R, P, a) { const g = R.g(); R.ton(YOL.rect(0, 0, 1, 1), .5, 0); g.save(); g.globalAlpha = a; g.fillStyle = 'rgb(28,18,10)'; g.filter = 'blur(4px)'; for (const p of (P.l || [P])) g.fill(p); g.restore(); }
// basit kemerli pencere (gök + sis; yangınsız): 518-527 saray odaları
function D_pencere(R, x0, y0, x1, y1, v = .8) { const w = x1 - x0, kl = YOL.P(q => { q.moveTo(x0, y1); q.lineTo(x0, y0 + w / 2); q.arc(x0 + w / 2, y0 + w / 2, w / 2, Math.PI, 0); q.lineTo(x1, y1); q.closePath(); });
  R.klipYol(kl); R.tonGrad(YOL.rect(x0 - 40, y0 - 40, w + 80, y1 - y0 + 80), v - .06, v + .06, y0, y1);
  { const r = rng(5), zy = y0 + (y1 - y0) * .7; R.ton(YOL.P(q => { q.moveTo(x0 - 40, y1 + 40); let x = x0 - 40; while (x < x1 + 40) { const bw = w * (.1 + r() * .14), bh = (y1 - y0) * (.04 + r() * .1); q.lineTo(x, zy - bh); if (r() < .5) q.lineTo(x + bw * .5, zy - bh - bw * .12); q.lineTo(x + bw, zy - bh); x += bw; } q.lineTo(x1 + 40, y1 + 40); q.closePath(); }), v - .22, 1, { kenar: false }); }
  R.klipBitir(); R.cizgi(kl, 14, .3, 1); }
// ses halkası: açık yaylar (kalabalığın coşkusu; Sabit 4)
function D_halka(R, x, y, u, s = 1) { if (u <= 0 || u >= 1) return; for (let i = 0; i < 3; i++) { const v = clamp(u * 1.4 - i * .25); if (v <= 0 || v >= 1) continue; R.cizgi(YOL.P(q => q.ellipse(x, y, (60 + 240 * v) * s, (24 + 90 * v) * s, 0, Math.PI * 1.12, Math.PI * 1.88)), 12 * s, 1, 1 - v * .8); } }

// Theodora ile Jüstinyen köşe çerçevesinde (P030-P033; merkez, Fable 13 Aralık: tanıştıkları anda 17 sn kahraman yoktu). Ekrana sabit (kat 8, p 0), sol üstte yırtık kenarlı açık kâğıt;
// içinde P029'un odası: solda Jüstinyen (tablion), sağda Theodora (kısa koyu manto, mor kurdele). o.gir 0..1 çerçeve soldan kayıp yapışır; o.don 0..1 Theodora asıl kareye döner; o.isik tablion ışığı
const D_CF = { x: 48, y: 44, w: 472, h: 320 };   /* v9: %18 büyük; sütun tepesi (P030) ve loca kemeri (P033) sağında kalır */
function D_cift(R, t, o = {}) { const { x, y, w, h } = D_CF, gr = o.gir ?? 1; if (gr <= 0) return;
  const dx = -(1 - E.out3(clamp(gr))) * (x + w + 60), X = v => x + dx + v, zy = y + h * .84, P = YOL, kart = C_yirtik(X(w / 2), y + h / 2, w, h, 31);
  R.kat(8, 0, .75); R.ton(kart, .84, 1, { kw: 4 }); R.klipYol(kart);
  R.ton(P.rect(X(-30), y - 30, w + 60, zy - y + 30), .56, 1, { kenar: false }); for (let i = 1; i < 4; i++) R.ton(P.rect(X(i * w / 4 - 4), y - 30, 8, zy - y + 30), .5, 1, { kenar: false });   /* P029'un odası: duvar panoları */
  R.ton(P.rect(X(-30), zy, w + 60, h), .7, 1, { kenar: false });
  C_dol(R, [P.poly([[X(40), y - 20], [X(130), y - 20], [X(330), zy + 60], [X(220), zy + 60]])], 'rgba(255,236,200,.22)', 6);   /* ışık şeridi */
  temasGolge(R, X(165), zy + 2, 35, 6); temasGolge(R, X(316), zy + 2, 33, 6);
  D_just(R, { x: X(165), y: zy, boy: 231, f: 1, sapka: null, basEgim: .03 * Math.sin(t * .8 + 1), ruzgar: .15 * Math.sin(t * 1.1) }, { isik: o.isik ?? .4 });
  { const tf = (o.don ?? 0) > .5 ? 1 : -1, tk = D_theo(R, { x: X(316), y: zy, boy: 217 * (1 + .006 * Math.sin(t * 1.6)), f: tf, ruzgar: .14 * Math.sin(t * 1.3 + 2), basEgim: .03 * Math.sin(t * .9) }, { kurd: 0 }); kurdele(R, tk, tf, 1.45); }   /* v9: mor toka küçük boyda seçilsin */
  R.klipBitir(); R.cizgi(kart, 5, .3, .85); }
// imparatoriçe Euphemia (merkez, Fable 13 Aralık: silueti Theodora'nınkiyle neredeyse aynıydı): yukarı açılan, üç yuvarlak dilimli taç (sivri diş, haç ve tepe süsü yok; okre bant tacın kenarı)
// + omuzdan eteğe genişleyen kaskatı uzun pelerin; dik duruş, çene hafif kalkık. Mor yok (mor yalnız Theodora). Döner { k, l }: l pelerin + gövde + taç (KAGIT.yat'a da verilir)
function D_euphYap(o) { const q = { cins: 'k', yas: .74, donem: '532', sapka: 'tac532', sac: 'topuz', basEgim: -.04, ...o }, k = KISI.yap(q), S = k.boy, r = KISI.yt('basR', q.yas) * S, [bx, by] = k.bas, [ox, oy] = k.omuz, f = q.f || 1, P = YOL;
  const tac = P.P(q => { const X = v => bx + v * r, Y = v => by + v * r; q.moveTo(X(-.8), Y(-.52)); q.lineTo(X(.8), Y(-.52)); q.lineTo(X(1.08), Y(-1.3)); q.quadraticCurveTo(X(.74), Y(-1.66), X(.36), Y(-1.32)); q.quadraticCurveTo(X(0), Y(-1.72), X(-.36), Y(-1.32)); q.quadraticCurveTo(X(-.74), Y(-1.66), X(-1.08), Y(-1.3)); q.closePath(); });   /* üç yuvarlak dilimli, yukarı açılan taç (silindir şapka ya da fes okunmasın; sivri diş yok) */
  const pel = P.poly([[ox - f * .02 * S - .12 * S, oy + .004 * S], [ox - f * .02 * S + .12 * S, oy + .004 * S], [ox + .165 * S, q.y - .012 * S], [ox - .165 * S, q.y - .012 * S]]);
  return { k, l: [pel, ...k.koyu.l, tac] }; }
function D_euph(R, o, m = {}) { const { k, l } = D_euphYap(o); R.koyu({ l }, { renk: m.renk, payA: m.payA }); if (k.ic.l.length) R.ic(k.ic, Math.max(1.4, k.boy * .004));
  D_okre(R, k.ustAcik.l[0], m.bantA ?? 1, k.boy < 320); if (k.vurgu.l[0]) D_ust(R, k.vurgu.l[0], R.renk(m.tas ?? .14), m.tasA ?? 1); return k; }

// ═══ D. Jüstinyen ═══
// P030 (115,01; 4,16 sn) geniş: taht salonu. `amcası`nda duvardaki gölge kâğıda döner (tahtın yanında ayakta yaşlı imparator); `zamanlar`da yaş geriye (0,8 → 0,3; 0,9 sn); `köylüydü`de mermer duvar sola kayar, yerine tarla; taht kütüğe döner
pf('P030', (R, st) => { const t = st.t, a = ey(st, 'amcasi', .5), z = ey(st, 'zamanlar', .9, E.io2), kk = ey(st, 'koyluydu', .6, E.io3), kay = kk * 3000;
  R.havuz(lerp(1080, 1000, kk), 560, lerp(760, 1200, kk), { kar: lerp(.5, .32, kk), isi: .16, renk: '255,222,170' }); R.kenarIsik({ katlar: [3], d: 4, r: 1100, a: .7, x: 700, y: 300 });
  // tarla (duvarın arkasında; duvar kayınca görünür)
  R.kat(0, .4, 0); R.tonGrad(YOL.rect(-800, -600, 3600, 1500), .64, .82, -100, 720); BSET.gok && BSET.gok(R, t, .66, .84);
  { const r = rng(4); R.ton(YOL.P(q => { q.moveTo(-800, 760); let x = -800; while (x < 2800) { const w = 80 + r() * 160; q.lineTo(x, 720 - r() * 50); x += w; } q.lineTo(2800, 760); q.closePath(); }), .46, 1, { kw: 3 }); }   // uzak ağaç sırası
  R.ton(YOL.rect(-800, 740, 3600, 900), .6, 1, { kenar: false }); for (let i = 0; i < 14; i++) R.cizgi(YOL.poly([[-900 + i * 260, 1200], [300 + i * 110, 760]], false), 5, .42, .7);   // tarla sürüm izleri (yakınsayan, kesişmez)
  for (const [x, s2] of [[300, 1], [1650, .8]]) R.koyu({ l: [YOL.rect(x - 8 * s2, 760 - 150 * s2, 16 * s2, 150 * s2), YOL.sp([[x - 80 * s2, 640 - 60 * s2], [x - 20 * s2, 560 - 120 * s2], [x + 70 * s2, 560 - 110 * s2], [x + 90 * s2, 640 - 50 * s2]], true, .9)] }, { pay: 3, payA: .5 });   // tarla ağaçları   // tarla sürüm izleri (yakınsayan, kesişmez)
  R.kat(1, .7, .4); R.ton(YOL.P(q => { q.moveTo(960, 908); q.lineTo(995, 895); q.lineTo(1002, 800); q.lineTo(1098, 800); q.lineTo(1105, 895); q.lineTo(1145, 908); q.closePath(); }), .3, 1, { kw: 3 }); R.ton(YOL.ell(1050, 800, 48, 12), .66, 1, { kenar: false }); R.cizgi(YOL.ell(1050, 800, 30, 7), 2, .4, .8); R.cizgi(YOL.ell(1050, 800, 14, 3.5), 2, .4, .8);   // kütük (halkalı kesik yüz, kök)
  // saray duvarı + taht (aynı kâğıt): köylüydü'de sola kayar (ton tuvali kaydırılır)
  R.kat(2, .7, .5); { const g = R.g(); g.save(); g.translate(-kay, 0); BIZANS.oda(R, t, { zy: 900, tohum: 6 }); BIZANS.sutun(R, 680, 905, 180, 100); BIZANS.sutun(R, 1460, 905, 180, 100);   /* v9: sol sütun sağa (köşe çerçevesi tepesine binmesin) */
    BIZANS.taht(R, 1000, 905, .62, 905 - 160, 1);
    // gölge: yaşlı imparatorun duvara düşen gölgesi (P029'un gölgesi); `amcası`nda söner, kâğıt figür gelir
    if (a < 1) { const gk = KISI.yap({ cins: 'e', yas: .8, donem: '532', sapka: 'tac532', x: 1300, y: 880, boy: 470, f: -1 }); g.save(); g.globalAlpha = .45 * (1 - a); g.fillStyle = 'rgb(28,18,10)'; g.filter = 'blur(3px)'; for (const p of gk.koyu.l) g.fill(p); g.restore(); }
    if (kay > 0) { g.fillStyle = 'rgba(20,12,6,.55)'; g.fillRect(2400, -400, 40, 1900); } g.restore(); }
  // amca: yaşlı imparator (yas 0,8: geniş omuz, kısa sakal; diadem bandı başın yuvarlağında, taşı koyu) → `zamanlar`da genç adam (0,3)
  R.kat(3, 1, .8); const yas = lerp(.8, .3, z); if (a > 0) D_kisi(R, { cins: 'e', yas, donem: '532', sapka: z < .55 ? 'tac532' : null, x: 1230, y: 905, boy: 400, f: -1, basEgim: .04 * Math.sin(t * .9) }, { renk: `rgba(24,19,15,${a})`, payA: a, bant: .5, bantA: a * (1 - z * 1.8), tasA: a * (1 - z * 1.8) });
  D_cift(R, t, { gir: clamp((t - st.at) / .45) });   /* ikili köşede kalır (P029'dan kesmede soldan yapışır) */
}, { amcasi: [1000, 380, 500, 540], zamanlar: [1100, 380, 300, 540], koyluydu: [0, 0, 1920, 900] },
  [[0, { x: 960, y: 560, z: 1 }], ['@amcasi', { x: 990, y: 570, z: 1.03 }], ['@zamanlar', { x: 1010, y: 580, z: 1.05 }, E.out3], ['@zamanlar+0.9', { x: 1012, y: 580, z: 1.052 }], [1, { x: 1000, y: 575, z: 1.07 }]]);

// P031 (119,17; 4,03 sn) orta: [K: Gizli] kodeks sayfasında köy yolu; ağaçlar kıpırdar. `köyünden`de köy evleri ışık alır; `torba`da koyu bohça yoldan kalkıp sırtına oturur; `çıkmış`ta yola yürür, köy arkada kalır
pf('P031', (R, st) => { const t = st.t, ky = ey(st, 'koyunden', .5), tb = ey(st, 'torba', .55, E.io2), c = ey(st, 'cikmis', 1.0, E.lin);
  R.havuz(900, 560, 1300, { kar: .3, isi: .12, renk: '255,226,180' }); R.kenarIsik({ katlar: [3], d: 4, r: 1300, a: .6, x: 300, y: 200 });
  D_sayfa(R); R.kat(1, .9, .4);
  R.ton(YOL.sp([[-300, 930], [600, 900], [1400, 912], [2400, 896], [2400, 1100], [-300, 1100]], true, .6), .72, 1, { kw: 4 });   // yol (açık kâğıt şeridi)
  for (const [x, w, h] of [[120, 150, 120], [300, 120, 150], [450, 160, 110]]) { R.ton(YOL.poly([[x, 900], [x, 900 - h], [x + w / 2, 900 - h - 60], [x + w, 900 - h], [x + w, 900]]), lerp(.26, .6, ky), 1, { kw: 3 }); R.ton(YOL.rect(x + w * .4, 900 - h * .55, w * .2, h * .55), lerp(.18, .36, ky), 1, { kenar: false }); }   // köy evleri (kesik)
  R.kat(2, .95, .6); for (const [x, s, ph] of [[560, 1, 0], [1460, 1.2, 1.3], [1860, .9, 2.1], [2300, 1.1, .6]]) { const sw = Math.sin(t * 1.4 + ph) * 10 * s; R.koyu({ l: [YOL.rect(x - 12 * s, 900 - 260 * s, 24 * s, 262 * s), YOL.sp([[x - 120 * s + sw, 900 - 230 * s], [x - 60 * s + sw, 900 - 420 * s], [x + 40 * s + sw * 1.2, 900 - 450 * s], [x + 130 * s + sw, 900 - 300 * s], [x + 60 * s, 900 - 220 * s]], true, .9)] }, { payA: .5 }); }   // ağaçlar (rüzgârla)
  const x = lerp(900, 1240, c), KO = { cins: 'e', yas: .3, donem: '532', x, y: 905, boy: 620, f: 1, poz: c > 0 && c < 1 ? 'yuru' : 'dur', faz: c * 1.6, go: Math.sin(c * Math.PI) * .9 + (c > 0 && c < 1 ? .1 : 0), kolPelerin: false }, k0 = KISI.yap(KO);
  // bohça: yolda (sol önde, figürün arkasında) → `torba`da kalkıp sırta (omuz altı, baş hizasının altında); figürün arkasındaki katmanda
  const [ox, oy] = k0.omuz, sx = ox - k0.boy * .12, sy = oy + k0.boy * .08, yx = 660, yy = 895, bx = lerp(yx, sx, tb), by = lerp(yy, sy, tb) - Math.sin(tb * Math.PI) * 90;
  R.kat(2, 1, .6); D_bohca(R, bx, by, k0.boy * .22, lerp(0, -.35, tb));
  R.kat(3, 1, .8); D_kisi(R, KO);
  D_kodeks(R, t); D_cift(R, t);
}, { koyunden: [100, 700, 600, 260], torba: [640, 560, 400, 380], cikmis: [850, 280, 600, 640] },
  [[0, { x: 900, y: 560, z: 1 }], ['@koyunden', { x: 930, y: 560, z: 1.02 }], ['@cikmis', { x: 960, y: 560, z: 1.03 }], [1, { x: 1160, y: 560, z: 1.05 }]]);

// P032 (123,2; 5,04 sn) geniş: zaman şeridi; figür yerinde yürür, zemin akar. `gelmiş`te sur kapısı arkasından geçer (kapının içi aydınlanır); `girmiş`te düz yüzlü kalkan sırtına kayar (bohça çıkar); `komutanı`nda miğfer başına yandan kayar, chlamys omzuna oturur
const D_P32 = { fx: 820, zy: 880, v: 300 };
pf('P032', (R, st) => { const t = st.t, lt = t - st.at, G = E_(st, 'gelmis') - st.at, K = E_(st, 'komutani') - st.at, g = ey(st, 'gelmis', .45), gi = ey(st, 'girmis', .5, E.io2), km = ey(st, 'komutani', .5, E.io2), { fx, zy, v } = D_P32;
  // iki aşama (Neon v1): dışarıda yol ve sur kapısı → içeride muhafız revakı; `komutanı`nda yürüyüş durur, dik durur
  const k0 = K - .4, yol = x => x < k0 ? v * x : v * k0 + v * .4 * E.out2(clamp((x - k0) / .8)), S0 = yol(lt), hiz = lt < k0 ? 1 : 1 - clamp((lt - k0) / .8), X = gx => gx - (S0 - yol(G));
  R.havuz(900, 520, 1400, { kar: .3, isi: .12, renk: '255,226,180' }); R.kenarIsik({ katlar: [3], d: 3, r: 1200, a: .6, x: 400, y: 200 });
  R.kat(0, .3, 0); R.tonGrad(YOL.rect(-800, -600, 3600, 1500), .62, .8, -100, 700);
  R.kat(1, .7, .5);
  { const kx = X(fx), sw = 2200; R.ton(YOL.P(q => { q.moveTo(kx - sw, zy); q.lineTo(kx - sw, 420); for (let i = 0; i < 22; i++) { const x0 = kx - sw + i * 110; q.lineTo(x0 + 70, 420); q.lineTo(x0 + 70, 450); q.lineTo(x0 + 110, 450); q.lineTo(x0 + 110, 420); } q.lineTo(kx + 220, 420); q.lineTo(kx + 220, zy); q.closePath(); }), .4, 1, { kw: 4 });   // sur: kapıdan sonra biter
    const kap = YOL.P(q => { q.moveTo(kx - 130, zy); q.lineTo(kx - 130, 620); q.arc(kx, 620, 130, Math.PI, 0); q.lineTo(kx + 130, zy); q.closePath(); }); R.ton(kap, lerp(.12, .66, g), 1, { kw: 3 });
    if (g > 0) { R.klipYol(kap); const r = rng(3); R.ton(YOL.P(q => { q.moveTo(kx - 150, zy); let x = kx - 150; while (x < kx + 150) { const bw = 50 + r() * 40, bh = 60 + r() * 90; q.lineTo(x, zy - bh); q.lineTo(x + bw * .5, zy - bh - bw * .3); q.lineTo(x + bw, zy - bh); x += bw; } q.lineTo(kx + 150, zy); q.closePath(); }), .46, g, { kenar: false }); R.klipBitir(); }
    // içeride: saray muhafız revakı (açık duvar, kalın sütunlar, kemerler); `komutanı`nda tam arkasında durur
    const rx = kx + 420; R.ton(YOL.rect(rx, 300, 3200, zy - 300), .6, 1, { kw: 4 }); R.ton(YOL.rect(rx, 280, 3200, 30), .48, 1, { kenar: false });
    for (let i = 0; i < 14; i++) { const cx = rx + 110 + i * 230; R.ton(YOL.P(q => { q.moveTo(cx + 30, zy); q.lineTo(cx + 30, 470); q.arc(cx + 115, 470, 85, Math.PI, 0); q.lineTo(cx + 200, zy); q.closePath(); }), .36, 1, { kenar: false }); R.ton(YOL.rect(cx - 18, 330, 48, zy - 330), .5, 1, { kw: 2 }); } }
  R.ton(YOL.rect(-800, zy, 3600, 700), .66, 1, { kenar: false }); for (let i = 0; i < 16; i++) { const x = ((i * 260 - S0) % 4160 + 4160) % 4160 - 1000; R.cizgi(YOL.poly([[x, zy + 40 + (i % 3) * 50], [x + 120, zy + 40 + (i % 3) * 50]], false), 3, .5, .6); }
  const KO = { cins: 'e', yas: .32, donem: '532', x: fx, y: zy + 8, boy: 340, f: 1, poz: hiz > .05 ? 'yuru' : 'dur', faz: S0 / 270, go: hiz, kolPelerin: km < .5, egim: -.03 * km }, k0p = KISI.yap(KO), [ox, oy] = k0p.omuz, S = k0p.boy;
  R.kat(2, 1, .6); if (gi < 1) D_bohca(R, ox - S * .12 - gi * 300, oy + S * .08 + gi * gi * 160, S * .22, -.35 - gi);
  /* sırttaki kalkan kalktı: çift çemberli disk ayna ya da büyüteç okunuyordu (Neon v5); duvardaki kalkan yeter */
  R.kat(3, 1, .8); const k = D_kisi(R, KO); if (km >= .5) D_ust(R, YOL.ell(ox + S * .05, oy + S * .03, S * .018, S * .018), R.renk(.85));
  if (km > 0) D_migfer(R, lerp(k.bas[0] + 620, k.bas[0], km), k.bas[1] - S * .025, S * .072);
  if (km > 0) { R.kat(2, 1, .6); for (const [dx, i] of [[-S * .42, 0], [S * .42, 1]]) { const gx = fx + dx + (1 - km) * (i ? 260 : -260); D_kisi(R, { cins: 'e', yas: .4 + i * .1, donem: '532', x: gx, y: zy + 4, boy: S * .92, f: 1 }, { payA: .5 }); R.ton(YOL.poly([[gx + S * .1, zy - S * 1.05], [gx + S * .115, zy - S * 1.05], [gx + S * .14, zy + 4], [gx + S * .125, zy + 4]]), .2, 1, { kenar: false }); } }   /* `komutanı`nda iki mızraklı muhafız hizaya girer (Neon v6: rütbe geçişi zayıftı); mızrak eğik, yatay kol yok */
  D_cift(R, t);
}, { gelmis: [690, 420, 260, 460], girmis: [700, 560, 200, 160], komutani: [700, 440, 260, 200] },
  [[0, { x: 900, y: 560, z: 1 }], ['@komutani', { x: 880, y: 600, z: 1.1 }], [1, { x: 875, y: 610, z: 1.14 }]]);
// P033 (128,24; 4,02 sn) orta: Hipodrom tribün içinden (tepeden değil); TEK LOCA SETİ (F_locaGovde: kemerli üst, sol merdiven, taş blok, asılı örtü; Neon: üçgen alınlıklı loca kalktı) ölçek 2,55; locada miğfersiz komutan (aynı adam), başında soluk bant.
// `imparator`da bant ışık alır, koyu taşı belirir (yukarıdan inen yok; 518) ve parapete yarım adım gelir; `ilan`da iki tribün ayağa kalkar (sıralar bir boy yukarı) ve baş dalgası; köşede ikili, Theodora `ilan`da locaya döner
pf('P033', (R, st) => { const t = st.t, im = ey(st, 'imparator', .4), ad = ey(st, 'imparator', .5, E.out2), il = ey(st, 'ilan', .3), ka = ey(st, 'ilan', .4, E.out3), LS = 2.55, lx = 1150, lf = 980;   /* v9: loca sağa (köşe çerçevesi kemere binmesin) */
  R.havuz(960, 420, 900, { kar: .45, isi: .16 + .08 * im, renk: '255,224,176' });   /* parıltı ve kenar ışığı yok: koyu loca önünde baş çevresi parlak kontur hale okunuyordu */
  R.kat(0, .3, 0); R.tonGrad(YOL.rect(-800, -900, 3600, 1300), .66, .8, -900, 300);
  R.kat(1, .55, .3); for (let k = 0; k < 14; k++) { const y = 60 + k * 95; R.ton(YOL.rect(-800, y, 3600, 95), .46 + (k % 2) * .05, 1, { kenar: false }); R.cizgi(YOL.poly([[-800, y + 3], [2800, y + 3]], false), 5, .22, .7); R.cizgi(YOL.poly([[-800, y - 1], [2800, y - 1]], false), 2, .8, .6); }   // tribün basamakları (kalın kenar)
  const dal = il > 0 ? .7 * Math.max(0, 1 - (t - E_(st, 'ilan')) / 1.6) : 0;
  R.kat(2, .7, .5); for (let k = 0; k < 9; k++) { const y = 150 + k * 95 - 26 * ka; KALABALIK.serit(R, { y, x0: -400, x1: 790 - k * 6, s: 9 + k * 1.2, tohum: 300 + k, t: t + k * .37, dalga: dal * (k % 2 ? 1 : .8) }); KALABALIK.serit(R, { y, x0: 1520 + k * 6, x1: 2600, s: 9 + k * 1.2, tohum: 320 + k, t: t + k * .29, dalga: dal * (k % 2 ? .8 : 1) }); }
  R.kat(3, 1, .8); F_locaGovde(R, { lx, lf, s: LS, icV: .2 });
  D_kisi(R, { cins: 'e', yas: .66, donem: '532', sapka: 'tac532', x: lx, y: lf + 8 * ad, boy: 540 * (1 + .06 * ad), f: -1, basEgim: .03 * Math.sin(t * .8) - .04 * ad }, { bantA: lerp(.35, 1, im), tasA: im, tas: .14 });
  R.kat(4, 1.05, .9); F_parapet(R, t, { lx, lf, s: LS, kat: false });   /* dolu taş parapet + asılı örtü (P052, F/G/H ile aynı) */
  /* ses halkası kalktı (merkez kararı, 13 Aralık: Wi-Fi simgesi okunuyordu; bütün film); bağırış ayağa kalkış ve baş dalgasıyla */
  D_cift(R, t, { don: clamp((t - E_(st, 'ilan')) / .25), isik: .4 + .4 * im });
}, { imparator: [1070, 390, 160, 130], ilan: [1680, 200, 180, 560] },
  [[0, { x: 960, y: 600, z: 1.02 }], ['@imparator-0.5', { x: 960, y: 565, z: 1.045 }, E.io2], [1, { x: 960, y: 540, z: 1.05 }]]);

// P034 (132,26; 5,8 sn) geniş: BİZANS oda, muhafız köşesi: miğfer ve kalkan duvarda göğüs hizasında kancada (amca yok); sehpada kapalı kalın kitap; toz ışığı. `yeğenini`de karşı kapıdan delikanlı girer (yas .3, küçük tablion); `okutmuş`ta kitap açılır; `varisi`nde arka duvara boş tahtın gölgesi düşer ve ona uzanır
pf('P034', (R, st) => { const t = st.t, y = ey(st, 'yegenini', .9, E.io2), o = ey(st, 'okutmus', .5), v = ey(st, 'varisi', .6, E.io2);
  R.havuz(900, 560, 900, { kar: .5, isi: .16, renk: '255,224,176', huzme: [[600, 230], [760, 230], [1160, 940], [860, 940]], t }); R.kenarIsik({ katlar: [3], d: 3, r: 900, a: .7, x: 700, y: 260 });
  R.kat(0, .6, 0); BIZANS.oda(R, t, { zy: 900, tohum: 11 }); D_pencere(R, 600, 220, 760, 520, .82);
  R.ton(YOL.P(q => { q.moveTo(1460, 905); q.lineTo(1460, 520); q.arc(1560, 520, 100, Math.PI, 0); q.lineTo(1660, 905); q.closePath(); }), .1, 1, { kw: 3 });   // karşı duvardaki kapı (mimari; açık geçit)
  // tahtın gölgesi (`varisi`): sol arkadan duvara düşer, delikanlıya doğru uzar
  if (v > 0) { R.kat(1, .6, 0); const g = R.g(); g.save(); g.translate(lerp(900, 1230, v), 0); g.scale(lerp(.35, 1.2, v), 1); g.translate(-1060, 0); D_golge(R, D_tahtGolge(1060, 905, 1.05), .4 * clamp(v * 2)); g.restore(); }
  R.kat(2, .85, .6); R.ton(YOL.rect(300, 640, 200, 14), .3, 1, { kw: 2 }); R.ton(YOL.poly([[320, 654], [340, 654], [330, 690]]), .3, 1, { kenar: false }); R.ton(YOL.poly([[460, 654], [480, 654], [470, 690]]), .3, 1, { kenar: false }); for (const [i, w, h, v] of [[0, 150, 16, .26], [1, 136, 14, .5], [2, 144, 18, .22], [3, 120, 12, .55]]) R.ton(YOL.rect(330 + (i % 2) * 8, 640 - 16 - i * 17 - h + 16, w, h), v, 1, { kw: 2 });   /* raf üstünde kodeks yığını (Neon v6: raftaki yarım küre ve duvardaki halka okunmuyordu; kaldırıldı) */
  R.ton(YOL.rect(820, 780, 220, 16), .38, 1, { kw: 3 }); R.ton(YOL.rect(836, 796, 12, 110), .3, 1, { kenar: false }); R.ton(YOL.rect(1012, 796, 12, 110), .3, 1, { kenar: false });   // alçak sehpa
  { const cx = 930, cy = 780; if (o <= 0) { R.ton(YOL.rect(cx - 70, cy - 34, 140, 34), .18, 1, { kw: 3 }); R.ton(YOL.rect(cx - 64, cy - 40, 128, 8), .7, 1, { kenar: false }); }
    else { R.ton(YOL.poly([[cx - 2, cy - 8], [cx - 150 * o, cy - 6], [cx - 150 * o, cy + 2], [cx, cy]]), .18, 1, { kw: 3 }); R.ton(YOL.poly([[cx + 2, cy - 8], [cx + 150 * o, cy - 6], [cx + 150 * o, cy + 2], [cx, cy]]), .18, 1, { kw: 3 });
      for (let i = 0; i < 4; i++) { const a = lerp(-1.4, -.2 - i * .35, o) * (i % 2 ? 1 : -1), L = 130; R.ton(YOL.poly([[cx, cy - 8], [cx + Math.sin(a) * L, cy - 8 - Math.cos(a) * L * .55], [cx + Math.sin(a) * L + 4, cy - 2 - Math.cos(a) * L * .55], [cx + 4, cy - 2]]), .86, 1, { kw: 2 }); } } }   // kitap: açılır, sayfalar kalkar
  R.kat(3, 1, .8); const jx = lerp(1560, 1300, y), yuru = y > 0 && y < 1;
  D_just(R, { x: jx, y: 905, boy: 400, f: -1, yas: .3, sapka: null, poz: yuru ? 'yuru' : 'dur', faz: y * 1.4, go: Math.sin(y * Math.PI), basEgim: v > .5 ? -.05 : .02 }, { tabK: .65, isik: clamp(1 - Math.abs(jx - 1200) / 500) });
}, { yegenini: [1240, 480, 420, 440], okutmus: [760, 620, 340, 180], varisi: [920, 340, 520, 580] },
  [[0, { x: 960, y: 560, z: 1 }], ['@yegenini', { x: 1010, y: 580, z: 1.04 }], ['@okutmus', { x: 1000, y: 590, z: 1.06 }, E.out3], ['@varisi', { x: 1060, y: 580, z: 1.08 }], [1, { x: 1070, y: 580, z: 1.1 }]]);

// P035 (138,06; 4,26 sn) orta: tek karede iki set, yırtık maskeyle ikiye bölünmüş: solda YOL-ŞERİT (sırtında koyu bohçalı genç köylü: amca), sağda HİPODROM-KUM (atkılı kız; altında yırtık kodeks sayfası parçası).
// `sarayda`da iki yarının üstünde aynı saray kemeri koyudan açığa çıkar; `gelen`de sol yarıda yol öne akar; `Theodora`da kızın atkısı rüzgârla açılır
pf('P035', (R, st) => { const t = st.t, s = ey(st, 'sarayda', .6), gl = ey(st, 'gelen', .5), th = ey(st, 'theodora', .6, E.out2), lt = t - st.at, yolAk = lt * 60 + (gl > 0 ? (t - E_(st, 'gelen')) * 340 : 0);
  R.havuz(960, 480, 1300, { kar: .32, isi: .12, renk: '255,226,180' }); R.kenarIsik({ katlar: [3], d: 4, r: 1200, a: .6, x: 960, y: 100 });
  const MX = 960, mask = side => YOL.P(q => { const r = rng(21); q.moveTo(side < 0 ? -800 : 2800, -600); q.lineTo(MX, -600); for (let y = -600; y <= 1700; y += 40) q.lineTo(MX + (r() - .5) * 26, y); q.lineTo(side < 0 ? -800 : 2800, 1700); q.closePath(); });
  // sol: yol şeridi
  R.kat(0, .5, 0); R.klipYol(mask(-1)); R.tonGrad(YOL.rect(-800, -600, 3600, 1500), .62, .8, -100, 700); R.ton(YOL.rect(-800, 700, 1800, 900), .5, 1, { kenar: false }); for (let i = 0; i < 14; i++) R.cizgi(YOL.poly([[-300 + i * 90, 760 + (i % 4) * 90], [-250 + i * 90, 752 + (i % 4) * 90]], false), 3, .4, .6);
  R.ton(YOL.poly([[360, 700], [500, 700], [1000, 1200], [-200, 1200]]), lerp(.74, .8, gl), 1, { kenar: false }); for (let i = 0; i < 9; i++) { const u = ((i / 9 + yolAk / 900) % 1), yy = 700 + u * u * 500, hw = 70 + u * u * 600; R.cizgi(YOL.poly([[430 - hw * .3, yy], [430 + hw * .3, yy]], false), 2 + u * 5, .58, .75); }   // akan yol çizgileri
  R.klipBitir();
  // sağ: Hipodrom kumu (uzak soluk tribün)
  R.kat(1, .5, 0); R.klipYol(mask(1)); R.ton(YOL.rect(900, -600, 1900, 2400), .5, 1, { kenar: false }); R.ton(YOL.rect(900, 300, 1900, 300), .4, 1, { kenar: false });
  for (let k = 0; k < 4; k++) for (const F of figurSirasi([[960, 330 + k * 60], [2300, 330 + k * 60]], 8 + k, 400 + k, { sik: 2.1, yj: .2, bas: true })) R.ton(F.P, .36, 1, { kenar: false });
  R.ton(YOL.rect(900, 580, 1900, 30), .46, 1, { kw: 3 }); R.ton(YOL.rect(900, 610, 1900, 900), .74, 1, { kenar: false }); R.sis(.2, '214,198,170'); R.klipBitir();
  R.ton(YOL.P(q => { const r = rng(21); q.moveTo(MX - 8, -600); for (let y = -600; y <= 1700; y += 40) q.lineTo(MX + (r() - .5) * 26 - 8, y); q.lineTo(MX + 8, 1700); for (let y = 1700; y >= -600; y -= 40) q.lineTo(MX + 8, y); q.closePath(); }), .88, 1, { kw: 3 });   // yırtık kâğıt kenarı (maske)
  // ortak saray kemeri (iki yarının üstünde; koyudan açığa)
  R.kat(2, .8, .5); R.ton(YOL.P(q => { q.moveTo(-200, -100); q.lineTo(2120, -100); q.lineTo(2120, 300); q.lineTo(1800, 300); q.lineTo(1800, 230); q.ellipse(960, 230, 840, 200, 0, 0, Math.PI, true); q.lineTo(120, 300); q.lineTo(-200, 300); q.closePath(); }), lerp(.12, .62, s), 1, { kw: 4 });
  for (let i = 0; i < 9; i++) { const an = Math.PI + (i + .5) / 9 * Math.PI, x = 960 + Math.cos(an) * 870, y = 230 + Math.sin(an) * 215; R.cizgi(YOL.poly([[x, y], [960 + Math.cos(an) * 790, 230 + Math.sin(an) * 185]], false), 3, lerp(.08, .4, s), .7); }   // kemer taşları
  // sol: genç köylü (yerinde yürür; sırtta bohça)
  const KO = { cins: 'e', yas: .32, donem: '532', x: 500, y: 905, boy: 600, f: 1, poz: 'yuru', faz: lt * 1.1 + gl * .2, go: 1 }, k0 = KISI.yap(KO);
  R.kat(2, 1, .6); D_bohca(R, k0.omuz[0] - k0.boy * .12, k0.omuz[1] + k0.boy * .08, k0.boy * .22, -.35);   // bohça sırtta (figürün arkasında)
  R.kat(3, 1, .8); D_kisi(R, KO);
  // sağ: atkılı kız (ayakta; P019a'dan sonra), altında yırtık kodeks sayfası parçası
  R.ton(YOL.poly([[1220, 920], [1520, 908], [1540, 962], [1470, 976], [1230, 970]]), .86, 1, { kw: 3 }); BSET.belge(R, 1240, 914, 280, 54, { a: .5, lh: 16, tohum: 3 }); R.ton(YOL.poly([[1236, 930], [1260, 922], [1250, 962]]), .2, .6, { kenar: false });
  const kz = KISI.yap({ ...KIZ, x: 1380, y: 925, boy: 640, f: -1, ruzgar: .2 * Math.sin(t * 1.3) + .5 * th }); R.koyu(kz.koyu); if (kz.ic.l.length) R.ic(kz.ic, 2.2);
  { const [ox, oy] = kz.omuz, L = lerp(40, 230, th), sw = Math.sin(t * 4) * 12 * th;   // atkı: omuzdan rüzgâra açılır (açık ton, mor değil; çocuklukta VURGU yok)
    R.ton(YOL.sp([[ox - 50, oy - 6], [ox + 46, oy - 4], [ox + 44, oy + 30], [ox + 40 + L * .5, oy + 40 + L * .45 + sw], [ox + 50 + L * .8, oy + 80 + L * .6 + sw * 1.4], [ox + 30 + L * .6, oy + 90 + L * .62 + sw], [ox + 34 + L * .3, oy + 60 + L * .4], [ox + 24, oy + 64], [ox - 46, oy + 30]], true, .7), .7, 1, { kw: 3 }); }   // aşağı-yana dalgalanır (omuz hizasında yatay uzanmaz: kol okunmasın)
  kurdele(R, kz, -1, 1.6);   // kurdele (Sabit 2 istisnası; ortak boy, Neon v2)
}, { sarayda: [0, 0, 1920, 320], gelen: [0, 700, 940, 380], theodora: [1380, 340, 360, 220] },
  [[0, { x: 960, y: 560, z: 1 }], [1, { x: 960, y: 570, z: 1.04 }]]);

// P036 (142,32; 4,17 sn) ayrıntı: [K: Gizli] kodeks sayfası; iki küçük karşılıklı kesik (Jüstinyen solda, kısa mantolu Theodora sağda), aralarında geniş boşluk.
// `Theodora'ya`da Theodora kesiği ışık alır; `tutkusu`nda Jüstinyen kesiği bir adım yürür, boşluk daralır; `Prokopios`ta tüy kalem ucu kenarda satırı bitirir ve kalkar
pf('P036', (R, st) => { const t = st.t, th = ey(st, 'theodoraya', .45), tu = ey(st, 'tutkusu', .8, E.io2), pr = ey(st, 'prokopios', .7, E.io2), lt = t - st.at;
  R.havuz(lerp(960, 1250, th), 620, lerp(1300, 520, th), { kar: lerp(.25, .5, th), isi: .14 + .12 * th, renk: '255,226,180', parla: { x: 1250, y: 700, r: 260, a: .3 * th } }); R.kenarIsik({ katlar: [3], d: 5, r: 700, a: .2 + .8 * th, x: 1500, y: 500 });
  D_sayfa(R, { tohum: 9 }); R.kat(1, .95, .3); BSET.belge(R, 200, 120, 1600, 860, { a: .35, tohum: 4 });
  R.ton(YOL.rect(240, 800, 1440, 10), .5, 1, { kenar: false });   // kesiklerin durduğu kâğıt çizgisi
  R.kat(3, 1, .8); const jx = lerp(560, 760, tu); D_just(R, { x: jx, y: 805, boy: 420, f: 1, sapka: null, poz: tu > 0 && tu < 1 ? 'yuru' : 'dur', faz: tu * .9, go: Math.sin(tu * Math.PI) }, { isik: .2 });
  D_theo(R, { x: 1260, y: 805, boy: 420, f: -1, ruzgar: .1 * Math.sin(t) }, { kurd: 1 });
  // tüy kalem: sayfanın sağ kenarında satırı bitirir ve kalkar
  R.kat(6, 1, .9); const sx = 1480, sy = 200, u = clamp(lt / (E_(st, 'prokopios') - st.at)); SAYFA.satir(R, sx, sy, 300, u, .16); SAYFA.kalem(R, sx + 300 * u + pr * 60, sy - 4 - pr * 140, { L: 380, a: -.95 - pr * .15 });
  D_kodeks(R, t, { tohum: 13 });
}, { theodoraya: [1150, 360, 260, 460], tutkusu: [500, 360, 420, 460], prokopios: [1440, 40, 460, 240] },
  [[0, { x: 960, y: 560, z: 1 }], [1, { x: 990, y: 560, z: 1.06 }]]);

// P037 (146,49; 6,02 sn) orta: kayıt kalkar (yasa olgu). Aynı iki kesik açık kâğıt zeminde; aralarında açık, tek kanatlı, düz yüzlü büyük kapı. `kapatıyor`da kanat kapanır; kamera kapıya iter;
// `rütbesindeki`de kanadın sol yarısına yamuk tablion kalıbı, `sahne`de sağ yarısına perde saçağı kalıbı yapıştırılır; `evlenemez`de kilit kenarına yakın kısa yatay sürgü oturur. Yazı yok
const D_KAPI = { x: 740, y: 980, w: 440, h: 760 };
pf('P037', (R, st) => { const t = st.t, k = ey(st, 'kapatiyor', .6, E.io2), r1 = ey(st, 'rutbesindeki', .3), s1 = ey(st, 'sahne', .3), e1 = ey(st, 'evlenemez', .3), { x, y, w, h } = D_KAPI;
  R.palet('krem'); R.havuz(lerp(700, 960, k), 480, 1100, { kar: .3, isi: .12, renk: '255,226,180' });
  R.kat(0, .5, 0); R.ton(YOL.rect(-800, -600, 3600, 2400), .84, 1, { kenar: false }); { const g = R.g(); g.save(); g.globalAlpha = .16; g.fillStyle = 'rgb(255,240,210)'; const sx = 200 + (t - st.at) * 60; g.beginPath(); g.moveTo(sx, -200); g.lineTo(sx + 300, -200); g.lineTo(sx + 700, 1300); g.lineTo(sx + 400, 1300); g.closePath(); g.fill(); g.restore(); }   // kayan ışık
  R.ton(YOL.rect(-800, 980, 3600, 600), .74, 1, { kenar: false });
  R.kat(1, .8, .5); D_just(R, { x: 400, y: 980, boy: 600, f: 1, sapka: null }, { isik: .3 }); D_theo(R, { x: 1520, y: 980, boy: 600, f: -1, ruzgar: .1 * Math.sin(t * .9) }, { kurd: 1 });
  R.kat(2, 1, .8); D_kapi(R, x, y, w, h, 1 - k, .5);
  if (k > .99) { D_tablionK(R, x + 140, y - h * .52, 1, r1); D_sacak(R, x + 320, y - h * .78, .9, s1);
    if (e1 > 0) D_surgu(R, x + w - 120 + 50 * (1 - e1), y - h * .45, 132); }
}, { kapatiyor: [740, 220, 440, 760], rutbesindeki: [800, 520, 160, 160], sahne: [960, 300, 220, 90], evlenemez: [1000, 560, 180, 60] },
  [[0, { x: 960, y: 560, z: 1 }], ['@kapatiyor', { x: 960, y: 560, z: 1.02 }], ['@rutbesindeki-0.35', { x: 960, y: 590, z: 1.14 }], ['@rutbesindeki', { x: 962, y: 590, z: 1.15 }, E.out3], ['@sahne', { x: 966, y: 590, z: 1.17 }, E.out3], ['@evlenemez', { x: 970, y: 590, z: 1.18 }, E.out3], [1, { x: 972, y: 590, z: 1.19 }]]);

// P038 (152,51; 5,56 sn) ayrıntı: [K: Gizli] kodeks sayfası; kalem ucu baştan akan yazı satırı yazıyor. `karısı`nda sol yarıya ayakta imparatoriçe kesiği yapıştırılır; `imparatoriçe`de diadem bandı ve koyu taşı ışık alır (başörtüsü yok);
// `bu`da sağ yarıdaki P037 kapısının sürgüsü titrer; `karşı`da kanada ikinci, daha kısa sürgü oturur (birincinin epey altında, kenardan farklı uzaklıkta; ortak eksen yok)
pf('P038', (R, st) => { const t = st.t, lt = t - st.at, ka = ey(st, 'karisi', .35), im = ey(st, 'imparatorice', .4), bu = ey(st, 'bu', .5, E.lin), kr = ey(st, 'karsi', .3);
  R.havuz(lerp(700, 960, im), 520, 1200, { kar: .3, isi: .12, renk: '255,226,180', parla: { x: 560, y: 300, r: 120, a: .3 * im } });
  D_sayfa(R, { tohum: 11 }); R.kat(1, .95, .3); BSET.belge(R, 200, 120, 1600, 860, { a: .3, tohum: 6 }); R.ton(YOL.rect(250, 860, 1450, 10), .5, 1, { kenar: false });
  // sol yarı: imparatoriçe Euphemia (yaşlıca kadın, tam boy kesik); başörtüsü yok, yukarı açılan dilimli taç (bandı alın hattında okre), taşı koyu
  R.kat(3, 1, .8); if (ka > 0) D_euph(R, { x: 560, y: 860 + (1 - ka) * 30, boy: lerp(720, 640, E.out2(ka)), f: 1, basEgim: -.02 - .06 * im }, { bantA: lerp(.35, 1, im) * ka, tas: .14, tasA: im * ka, payA: ka });   /* D_euph: yüksek taç + kaskatı pelerin (Theodora'dan ayrılsın); `imparatoriçe`de çenesi kalkar */
  // sağ yarı: P037 kapısı (küçük kesik) + birinci sürgü (titrer) + ikinci sürgü
  R.kat(2, 1, .7); const kx = 1150, ky = 860, kw = 300, kh = 520; D_kapi(R, kx, ky, kw, kh, 0, .5); D_tablionK(R, kx + 95, ky - kh * .52, .68, 1); D_sacak(R, kx + 215, ky - kh * .78, .6, 1);
  D_surgu(R, kx + kw - 86 + Math.sin(bu * 40) * 6 * (1 - bu), ky - kh * .45 + Math.cos(bu * 33) * 3 * (1 - bu), 92, 0);
  if (kr > 0) D_surgu(R, kx + kw - 70 + 40 * (1 - kr), ky - kh * .2, 76, 0);
  // kalem ucu: sayfanın üstünde baştan akan satır
  R.kat(6, 1, .9); const u = clamp(lt / 5.2), sx = 300, sy = 170; SAYFA.satir(R, sx, sy, 1300, u, .16); SAYFA.kalem(R, sx + 1300 * u, sy - 4, { L: 380, a: -.95 });
  D_kodeks(R, t, { tohum: 15 });
}, { karisi: [420, 200, 300, 680], imparatorice: [490, 200, 140, 100], bu: [1340, 580, 140, 60], karsi: [1260, 720, 140, 60] },
  [[0, { x: 960, y: 540, z: 1 }], [1, { x: 980, y: 545, z: 1.05 }]]);

// P039 (158,07; 5,24 sn) geniş: BİZANS oda; sağda iki kısa sürgülü tek kanatlı kapı, solda ayakta imparatoriçe: iki engel aynı karede; ışık şeridi baştan kayıyor. `engel`de kapı ve imparatoriçe koyudan açığa çıkar;
// `ölüyor`da imparatoriçenin kâğıdı tabanına yatar (KAGIT.yat, 0,5 sn; Sabit 4), yerinde tek parça açık taban izi; `yasa`da iki sürgü kanattan döşemeye düşer, paralel ve yatık kalır (çaprazlanmaz)
const D_EU = { x: 520, y: 900, boy: 380 };
const D_EU_IZ = HIPO.tabanIz(D_EU.x - 130, D_EU.y - 2, 110, 11, 23);   /* v10: iz yatan gövdenin altında (ayak ucundan sağa taşan krem çubuk kalktı) */
pf('P039', (R, st) => { const t = st.t, lt = t - st.at, en = ey(st, 'engel', .6), ol = ey(st, 'oluyor', .5, E.lin), ys = ey(st, 'yasa', .5, E.in2), { x, y, boy } = D_EU;
  R.havuz(960, 520, lerp(560, 1300, en), { kar: lerp(.72, .4, en), isi: .14, renk: '255,224,176' }); R.kenarIsik({ katlar: [3], d: 3, r: 1200, a: .3 + .5 * en, x: 960, y: 260 });
  R.kat(0, .6, 0); BIZANS.oda(R, t, { zy: 900, tohum: 9 }); { const g = R.g(); g.save(); g.globalAlpha = .14; g.fillStyle = 'rgb(255,240,210)'; const sx = 300 + lt * 70; g.beginPath(); g.moveTo(sx, 170); g.lineTo(sx + 200, 170); g.lineTo(sx + 520, 1200); g.lineTo(sx + 320, 1200); g.closePath(); g.fill(); g.restore(); }   // kayan ışık şeridi
  R.kat(2, .85, .6); BIZANS.sutun(R, 960, 905, 180, 100);
  const kx = 1250, kw = 300, kh = 560; D_kapi(R, kx, 900, kw, kh, 0, .5); D_tablionK(R, kx + 95, 900 - kh * .52, .68, 1); D_sacak(R, kx + 215, 900 - kh * .78, .6, 1);   // P037-P040 sürekliliği: aynı ton, aynı iki kalıp
  for (const [sx, sy, w, dx] of [[kx + kw - 120, 900 - kh * .45, 126, -50], [kx + kw - 76, 900 - kh * .2, 82, 40]])   /* P037-P038 ile aynı yükseklik, ikisi de kasaya değer (Neon v5) */ { const yy = lerp(sy, 916 + (dx > 0 ? 10 : 0), ys), xx = sx + dx * ys, a = ys * (dx > 0 ? .05 : .02); D_surgu(R, xx, yy, w, a); }
  R.kat(3, 1, .8);
  const EU = { x, y, boy, f: 1, basEgim: -.04 + .02 * Math.sin(t * .6) }, { k, l: kl } = D_euphYap(EU);   /* P038 ile aynı imparatoriçe: yüksek taç + kaskatı pelerin */
  if (ol <= 0) D_euph(R, EU, { tas: .14 });
  else {   /* v9 (merkez): dikey çökme yok (taç kulp, pelerin çan okunuyordu); P108'in devrilme dili: bütün gövde taç ve pelerinle birlikte ayak ucundan yana döner, yerde siluet kalır; taban izi */
    const kk = E.out2(ol), M = new DOMMatrix().translate(x, y).scale(1, lerp(1, .7, kk)).rotate(-88 * kk).translate(-x, -y);
    R.kat(1, 1, 0); R.ton(D_EU_IZ, .9, E.out2(clamp((ol - .6) / .4)), { kw: 2 });   /* iz gövde üstüne inerken belirir */
    R.kat(3, 1, .7); R.koyu({ l: kl.map(q => yolMat(q, M)) }, { pay: 3, payA: .55 }); D_okre(R, yolMat(k.ustAcik.l[0], M), 1, true); }
}, { engel: [300, 300, 1400, 640], oluyor: [400, 440, 260, 480], yasa: [1300, 420, 300, 520] },
  [[0, { x: 960, y: 560, z: 1 }], ['@engel', { x: 960, y: 560, z: 1.03 }], ['@oluyor-0.35', { x: 900, y: 580, z: 1.07 }], ['@oluyor', { x: 898, y: 580, z: 1.075 }, E.out3], ['@yasa', { x: 920, y: 580, z: 1.08 }], [1, { x: 930, y: 578, z: 1.09 }]]);

// P040 (163,31; 4,04 sn) orta: tek kanatlı kapı ve önündeki döşeme; sürgüler düşmüş, döşemede paralel. Kapının önünde, ışığın kenarında Theodora'nın tam boy silueti (kısa sahne mantosu, kurdele).
// `kadın`da kanadın sağ yarısındaki perde saçağı kalıbı sökülüp döşemeye düşer (sahneyi bırakan kadın; `bırakan` seyreltildi); `senatörle`de kanat açılır, ardında aydınlık saray salonu, tablion kalıbı ışık alır; Theodora kapıya yürür (geçiş)
pf('P040', (R, st) => { const t = st.t, kd = ey(st, 'kadin', .55, E.in2), se = ey(st, 'senatorle', .6, E.io2), yu = clamp((t - E_(st, 'senatorle') - .25) / 1.2), kx = 820, kw = 420, kh = 720, ky = 960;
  R.havuz(lerp(820, 1040, se), 560, lerp(900, 1200, se), { kar: .5, isi: .16, renk: '255,226,180', parla: { x: 1030, y: 600, r: 260, a: .3 * se } }); R.kenarIsik({ katlar: [3], d: 5, r: 1000, a: 1, x: lerp(1400, 1040, se), y: 500 });
  R.kat(0, .6, 0); BIZANS.oda(R, t, { zy: 960, tohum: 14 });
  // kapının ardındaki aydınlık salon (dama döşeme, sütun): kanat açılınca görünür
  R.kat(1, .8, 0); R.klipYol(YOL.rect(kx, ky - kh, kw, kh)); R.ton(YOL.rect(kx - 20, ky - kh - 20, kw + 40, kh + 40), .86, 1, { kenar: false });
  for (let j = 0; j < 4; j++) for (let i = 0; i < 6; i++) if ((i + j) % 2) R.ton(YOL.poly([[kx + i * 80 - j * 10, ky - 160 + j * 40], [kx + i * 80 + 80 - j * 10, ky - 160 + j * 40], [kx + i * 80 + 80 - (j + 1) * 10, ky - 120 + j * 40], [kx + i * 80 - (j + 1) * 10, ky - 120 + j * 40]]), .62, 1, { kenar: false });
  R.ton(YOL.rect(kx + 250, ky - kh + 40, 56, kh - 200), .72, 1, { kw: 2 }); R.ton(YOL.rect(kx + 236, ky - kh + 30, 84, 26), .66, 1, { kenar: false }); R.klipBitir();
  R.kat(2, .9, .6); const ww = D_kapi(R, kx, ky, kw, kh, se, .5, null);
  const kq = ww / kw;   // kalıplar kanatla birlikte daralır
  D_tablionK(R, kx + 140 * kq, ky - kh * .52, kq, 1, lerp(.56, .8, se));
  if (kd < 1) D_sacak(R, kx + 320 * kq, ky - kh * .78, .9 * kq, 1, kd);
  else { const r = rng(2); R.ton(YOL.poly([[1060, 978], [1250, 974], [1252, 992], [1062, 996]]), .3, 1, { kw: 2 }); for (let i = 0; i < 6; i++) R.ton(YOL.ell(1080 + i * 30, 1002, 14, 8), .3, 1, { kenar: false }); }   // saçak döşemede
  R.ton(YOL.poly([[1100, 972], [1186, 966], [1188, 982], [1102, 988]]), .2, 1, { kw: 2 }); R.ton(YOL.poly([[1180, 1000], [1240, 996], [1242, 1012], [1182, 1016]]), .2, 1, { kw: 2 });   // düşmüş sürgüler (paralel, yatık)
  R.kat(3, 1, .9); const tx = lerp(560, 760, E.io2(yu)), yur = yu > 0 && yu < 1;
  D_theo(R, { x: tx, y: 975, boy: 700, f: 1, poz: yur ? 'yuru' : 'dur', faz: yu * 1.2, go: Math.sin(yu * Math.PI), ruzgar: .12 * Math.sin(t * .9) }, { kurd: 1 });
}, { kadin: [1120, 160, 260, 860], senatorle: [820, 240, 420, 720] },
  [[0, { x: 900, y: 560, z: 1.02 }], ['@kadin', { x: 920, y: 560, z: 1.04 }], ['@senatorle', { x: 900, y: 560, z: 1.06 }, E.out3], [1, { x: 880, y: 560, z: 1.09 }]]);

// P041 (167,35; 3,81 sn) yakın: [K: Gizli] kodeks sayfasında yasa levhası (okunmaz satırlar). `yasa`da kalem ucu levhaya bir akan yazı satırı yazar; `isteğiyle`de levhanın altına Jüstinyen'in tablionu biçiminde yamuk mühür basılır
pf('P041', (R, st) => { const t = st.t, ys = clamp((t - E_(st, 'yasa')) / 1.0), ys0 = ey(st, 'yasa', .3), ist = ey(st, 'istegiyle', .25, E.out2);
  R.havuz(960, 520, 1200, { kar: .3, isi: .12, renk: '255,226,180' }); D_sayfa(R, { tohum: 17, v: .8 });
  R.kat(1, 1, .6); R.ton(YOL.rect(520, 180, 880, 660), .9, 1, { kw: 5 }); R.ton(YOL.rect(548, 208, 824, 604), .86, 1, { kenar: false }); BSET.belge(R, 580, 250, 760, 420, { a: .45, lh: 40, tohum: 22 });   // yasa levhası (okunmaz)
  R.kat(4, 1, .8); SAYFA.satir(R, 600, 250, 700, ys, .12);
  if (ist > 0) { const sc = lerp(1.4, 1, ist), cx = 960, cy = 720, r = rng(41), dis = [], ic = []; for (let k = 0; k < 22; k++) { const a = k / 22 * TAU, q = 1 + (r() - .5) * .22; dis.push([cx + Math.cos(a) * 64 * q * sc, cy + Math.sin(a) * 60 * q * sc]); ic.push([cx + Math.cos(a) * 40 * sc, cy + Math.sin(a) * 38 * sc]); }
    R.ton(YOL.sp(dis, true, .8), .2, 1, { kw: 3 }); R.ton(YOL.sp(ic, true, .9), .3, 1, { kenar: false }); }   /* yuvarlak balmumu mühür, kenarı düzensiz (yamuk mühür saksı ya da kova okunuyordu; Neon v5); kırmızı yok */
  R.kat(6, 1, .9); const kxu = ys0 > 0 ? 600 + 700 * ys + (ys >= 1 ? (t - E_(st, 'yasa') - 1) * 120 : 0) : lerp(1500, 600, clamp((t - st.at) / (E_(st, 'yasa') - st.at)) ** .7), kyu = ys0 > 0 ? 246 - (ys >= 1 ? Math.min(160, (t - E_(st, 'yasa') - 1) * 300) : 0) : 120;
  SAYFA.kalem(R, kxu, kyu, { L: 380, a: -.95 });
  D_kodeks(R, t, { tohum: 19 });
}, { yasa: [580, 200, 760, 100], istegiyle: [860, 640, 200, 170] },
  [[0, { x: 960, y: 520, z: 1.1 }], [1, { x: 960, y: 540, z: 1.2 }]]);

// P042 (171,16; 2,65 sn) ayrıntı: bel hizasında iki giysi kenarı yan yana, baş kadraj dışında: solda Jüstinyen'in koyu chlamys ön kenarı ve yamuk tablionu, sağda Theodora'nın kısa sahne mantosunun ön kenarı (belde çapraza döner); aralarında dar karanlık; vela gölgesi kayıyor.
// `beş`te aradaki karanlığa pencereden eğik ince ışık şeridi düşer; `evleniyorlar`da iki kenar birbirine kayar ve aynı ışığa girer
pf('P042', (R, st) => { const t = st.t, lt = t - st.at, b = ey(st, 'bes', .35), e = ey(st, 'evleniyorlar', .6, E.io2);
  // Neon v1: kadraj açıldı; BİZANS odada iki siluet yan yana (tam boy), aralarında dar karanlık; `beş`te araya eğik ışık; `evleniyorlar`da birbirine kayar, chlamys ve manto kenarı birleşir
  R.havuz(960, 560, lerp(560, 900, e), { kar: .55, isi: .14 + .08 * b, renk: '255,226,180' }); R.kenarIsik({ katlar: [3], d: 4, r: 900, a: .4 + .5 * b, x: 960, y: 300 });
  R.kat(0, .6, 0); BIZANS.oda(R, t, { zy: 960, tohum: 3 });
  if (b > 0) { const g = R.g(); g.save(); g.globalAlpha = .4 * b; g.fillStyle = 'rgb(255,238,200)'; g.beginPath(); g.moveTo(760, 160); g.lineTo(880, 160); g.lineTo(1200, 1100); g.lineTo(1040, 1100); g.closePath(); g.fill(); g.restore(); }   // pencereden eğik ışık (dikey şerit değil)
  { const g = R.g(); g.save(); g.globalAlpha = .16; g.fillStyle = 'rgb(20,12,6)'; const vx = -600 + lt * 300; g.beginPath(); g.moveTo(vx, 160); g.lineTo(vx + 380, 160); g.lineTo(vx + 120, 1200); g.lineTo(vx - 260, 1200); g.closePath(); g.fill(); g.restore(); }   // vela gölgesi kayar
  R.kat(2, .85, .6); BIZANS.sutun(R, 330, 965, 180, 100); BIZANS.sutun(R, 1600, 965, 180, 100);
  R.kat(3, 1, .9); const yu = e > 0 && e < 1;
  D_just(R, { x: lerp(760, 880, e), y: 975, boy: 660, f: 1, sapka: null, poz: yu ? 'yuru' : 'dur', faz: e * .5, go: Math.sin(e * Math.PI) * .7 }, { isik: .2 + .3 * b });
  D_theo(R, { x: lerp(1170, 1040, e), y: 975, boy: 660, f: -1, poz: yu ? 'yuru' : 'dur', faz: e * .5, go: Math.sin(e * Math.PI) * .7, ruzgar: .1 * Math.sin(t) }, { kurd: 1 });

}, { bes: [780, 160, 420, 900], evleniyorlar: [620, 280, 680, 700] },
  [[0, { x: 960, y: 560, z: 1.0 }], ['@evleniyorlar', { x: 960, y: 570, z: 1.04 }], [1, { x: 960, y: 575, z: 1.06 }]]);
// P043 (173,81; 4,34 sn) geniş: salon; iki figür tahtın önünde ayakta (Jüstinyen; Theodora kısa mantoda, kurdele), başlarında baştan soluk bant. Damga 1 NİSAN 527 (`Nisan`, sözcüksüz: 0,36 sn).
// `yirmi`de tahtın arkasındaki vela açılır, pencere ışığı tahtın önüne düşer; `ikisi`nde ikisi aynı anda ışığa adım atar; `taç`ta iki bant ışık alır (diadem), Theodora'nın mantosu karanlıktan VURGU yarı değerine çıkar (+ yaka incileri), kurdele söner
pf('P043', (R, st) => { const t = st.t, yi = ey(st, 'yirmi', .6), ik = ey(st, 'ikisi', .6, E.io2), tc = ey(st, 'tac', .6, E.out2);
  R.havuz(960, 560, lerp(520, 900, yi), { kar: lerp(.7, .45, yi), isi: lerp(.06, .2, yi), renk: '255,226,180', kat: 2 }); R.kenarIsik({ katlar: [3], d: 4, r: 1000, a: .3 + .6 * yi, x: 960, y: 300 });
  R.kat(0, .6, 0); BIZANS.oda(R, t, { zy: 900, tohum: 5 });
  R.kat(1, .75, .4); D_pencere(R, 820, 240, 1100, 760, .84); { const g = R.g(); g.save(); g.globalAlpha = .3 * yi; g.fillStyle = 'rgb(255,238,200)'; g.beginPath(); g.moveTo(820, 760); g.lineTo(1100, 760); g.lineTo(1240, 1100); g.lineTo(700, 1100); g.closePath(); g.fill(); g.restore(); }   // pencere ışığı tahtın önüne
  for (const [x0, x1, bg] of [[700, 960, 760], [960, 1220, 1160]]) { const a = yi * 260 * (x0 < 960 ? -1 : 1); BIZANS.perde(R, x0 + a, x1 + a, 200, 900, t, { bag: x0 < 960 ? 720 + a : 1200 + a, v: .66 }); }   // vela: iki yana açılır
  R.kat(2, .85, .6); BIZANS.sutun(R, 480, 905, 180, 100); BIZANS.sutun(R, 1440, 905, 180, 100); BIZANS.taht(R, 1000, 905, .62, 905 - 165, 1);
  R.kat(3, 1, .9); const sx = 90 * ik, dm = ey(st, 'tac', .6, E.io2);
  const JO = { x: 640 + sx, y: 935, boy: 380, f: 1, sapka: null, poz: ik > 0 && ik < 1 ? 'yuru' : 'dur', faz: ik * .6, go: Math.sin(ik * Math.PI) }, TO = { x: 1330 - sx, y: 935, boy: 380, f: -1, poz: ik > 0 && ik < 1 ? 'yuru' : 'dur', faz: ik * .6, go: Math.sin(ik * Math.PI), ruzgar: .08 * Math.sin(t) };
  D_just(R, JO, { isik: ik * .6 });
  D_theo(R, TO, { man: D_mix(D_MK, D_YARI, tc), yaka: tc, kurd: 1 - tc, icRenk: tc > .5 ? 'rgba(30,16,12,.55)' : undefined });
  // `taç`: iki başa sade diadem yukarıdan kayarak iner (0,5 sn; merkez kararı, Neon v1). Koyu bant; Theodora'nın taşı VURGU, Jüstinyen'inki koyu. Başın arkasında ışık ya da kemer yok
  if (dm > 0) for (const [o, tas] of [[{ ...JUST, ...JO, sapka: 'tac532' }, R.renk(.1)], [{ ...THEO, yas: .32, ...TO, imza: 'manto', sapka: 'tac532' }, V_TAM]]) { const kd = KISI.yap(o), u = 1 - dm, [hx, hy] = kd.bas, m = new DOMMatrix().translate(o.f * 6 * u, -20 * u), A = clamp(dm * 2.5);   // kısa yol (20 px): bant baştan başın tepesine değer; başın üstünde boşlukta asılı halka (hale) oluşmaz
    D_okre(R, yolMat(kd.ustAcik.l[0], m), A, true); if (kd.vurgu.l[0]) D_ust(R, yolMat(kd.vurgu.l[0], m), tas, A); }
}, { yirmi: [700, 160, 520, 760], ikisi: [560, 520, 860, 420], tac: [600, 500, 800, 220] },
  [[0, { x: 960, y: 560, z: 1 }], ['@yirmi', { x: 975, y: 565, z: 1.03 }], ['@ikisi', { x: 980, y: 570, z: 1.05 }], ['@tac', { x: 985, y: 575, z: 1.07 }, E.out3], ['@tac+0.6', { x: 986, y: 575, z: 1.071 }], [1, { x: 986, y: 575, z: 1.075 }]],
  { ust: (ctx, st) => { const ta = st.at + .36, te = ta + 2.6; if (st.t < ta || st.t > te) return; const u = clamp((st.t - ta) / .18), a = clamp((te - st.t) / .2), sc = lerp(1.35, 1, E.out2(u));   // damga (P006 ile aynı biçim; y ≤ 880)
    ctx.save(); ctx.globalAlpha = a; ctx.translate(420, 160); ctx.rotate(-.04); ctx.scale(sc, sc); const s = trBuyuk('1 Nisan 527'); ctx.font = '400 104px "Bebas Neue"'; ctx.letterSpacing = '4px'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    const w = ctx.measureText(s).width + 76; ctx.strokeStyle = 'rgba(236,226,204,.92)'; ctx.lineWidth = 5; ctx.strokeRect(-w / 2, -80, w, 160); ctx.lineWidth = 2; ctx.strokeRect(-w / 2 + 12, -68, w - 24, 136);
    ctx.fillStyle = 'rgba(236,226,204,.95)'; ctx.shadowColor = 'rgba(0,0,0,.5)'; ctx.shadowBlur = 18; ctx.fillText(s, 0, 4); ctx.restore(); } });

// P044 (178,15; 6,55 sn) orta: Hipodrom kum düzeyi, gündüz. Neon v1 düzeltmesi: tek ölçek (tribün, loca, pencere aynı uzaklıkta); önde açık kâğıt yırtığı içinde geçmiş: kumda oturan çocuk Theodora (dizKalkik + kurdele).
// `kız`da yırtık açılır (geçmiş katmanı); `imparatoriçe`de saray penceresinde manto yarı değerden tam değere ışıkla açılır (karanlıkta kaybolmaz); kamera locaya yükselir; `locası`nda loca örtüsü açılır, locada yalnız Jüstinyen
const D_YIRTIK = (() => { const r = rng(44), q = []; for (let i = 0; i < 22; i++) { const a = i / 22 * TAU, rr = 1 + (r() - .5) * .16 + (i % 2 ? .05 : -.05); q.push([Math.cos(a) * rr, Math.sin(a) * rr]); } return q; })();
pf('P044', (R, st) => { const t = st.t, kz = ey(st, 'kiz', .5, E.out2), im = ey(st, 'imparatorice', .6), lc = ey(st, 'locasi', .6, E.io2), zy = 640, lx = 960;
  R.havuz(lerp(900, 1080, im), lerp(700, 400, im), 1400, { kar: .34, isi: .14, renk: '255,226,180' }); // kenar ışığı yok: koyu pencere ve loca önünde baş çevresi parlak kontur hale okunuyordu (Neon v2)
  // saray cephesi + düz lentolu pencere (tribünün hemen ardında, aynı uzaklık)
  R.kat(0, .9, 0); R.tonGrad(YOL.rect(-800, -900, 3600, 1000), .66, .78, -900, 0); R.ton(YOL.rect(-800, -60, 3600, 400), .5, 1, { kw: 3 }); for (let i = 0; i < 9; i++) R.ton(YOL.rect(-500 + i * 300, -40, 26, 360), .44, 1, { kenar: false });
  const wx0 = 1180, wy0 = 40, wx1 = 1420, wy1 = 330; R.ton(YOL.rect(wx0 - 20, wy0 - 20, wx1 - wx0 + 40, wy1 - wy0 + 40), .3, 1, { kw: 3 }); R.ton(YOL.rect(wx0 - 36, wy0 - 38, wx1 - wx0 + 72, 22), .36, 1, { kw: 2 });
  R.ton(YOL.rect(wx0, wy0, wx1 - wx0, wy1 - wy0), lerp(.14, .26, im), 1, { kenar: false });
  // pencerede imparatoriçe: manto `taç`tan beri yarı değerde mor; `imparatoriçe`de ışıkla tam değere
  R.kat(1, .9, .3); D_theo(R, { x: (wx0 + wx1) / 2 + 10, y: wy1 + 4, boy: 250, f: -1, yas: .45, ruzgar: .06 * Math.sin(t * .7) }, { man: D_mix(D_YARI, D_TAM, im), yaka: .6 + .4 * im, kurd: 0, icRenk: 'rgba(30,16,12,.55)' });
  { const kd = KISI.yap({ ...THEO, yas: .45, imza: 'manto', sapka: 'tac532', x: (wx0 + wx1) / 2 + 10, y: wy1 + 4, boy: 250, f: -1 }); D_okre(R, kd.ustAcik.l[0], 1, true); D_ust(R, kd.vurgu.l[0], V_TAM); }   // diadem (P043'teki gibi)
  R.ton(YOL.rect(wx0 - 26, wy1, wx1 - wx0 + 52, 20), .34, 1, { kw: 3 });
  // tribün (tek ölçek: baş yarıçapı ~15 px) + loca (aynı ölçekte: içindeki Jüstinyen tribündeki bir kişinin boyunda)
  R.kat(2, .9, .5); R.ton(YOL.rect(-800, 330, 3600, zy - 330), .42, 1, { kenar: false }); for (let k = 0; k < 4; k++) R.ton(YOL.rect(-800, 350 + k * 72, 3600, 6), .34, 1, { kenar: false });
  const lf = 560;   /* loca: TEK LOCA SETİ (F_locaGovde ölçek 1: kemerli üst, sol merdiven arena duvarına iner, taş blok, asılı örtü; Neon: üçgen alınlık kalktı) */
  { const fig = []; for (let k = 0; k < 4; k++) for (const F of figurSirasi([[-700, 400 + k * 72], [2700, 400 + k * 72]], 14 + k * .6, 520 + k, { sik: 2.2, yj: .2, bas: true })) if (Math.abs(F.x - lx) > 215 && !(F.x > 440 && F.x < lx - 150 && F.y > 500)) fig.push(F); R.koyu({ l: fig.map(F => F.P) }, { pay: 2, payA: .3 }); }
  F_locaGovde(R, { lx, lf, zy: zy + 4, s: 1, icV: lerp(.14, .3, lc) });
  D_just(R, { x: lx, y: lf, boy: 220, f: -1, sapka: 'tac532', basEgim: .02 * Math.sin(t) }, { bant: .3, tas: .14, isik: lc });
  R.kat(3, .9, .5); for (const sg of [-1, 1]) { const a2 = lc * 126, x0 = lx + sg * (a2 + 2), x1 = lx + sg * 144; if (Math.abs(x1 - x0) > 4) { R.ton(YOL.poly([[x0, 338], [x1, 338], [x1, 496], [x0 + sg * 6 * Math.sin(t * 1.3), 496]]), .52, 1, { kw: 2 }); for (let i = 1; i < 3; i++) R.cizgi(YOL.poly([[lerp(x0, x1, i / 3), 346], [lerp(x0, x1, i / 3), 488]], false), 2, .42, .45); } }   /* loca perdesi `locası`nda iki yana açılır */
  F_parapet(R, t, { lx, lf, s: 1, kat: false });   // dolu taş parapet + asılı örtü
  R.ton(YOL.rect(-800, zy - 26, 3600, 30), .46, 1, { kw: 3 });
  // kum
  R.kat(4, .95, .4); R.ton(YOL.rect(-800, zy, 3600, 1400), .74, 1, { kenar: false }); { const r = rng(7); for (let i = 0; i < 40; i++) { const y = zy + 20 + r() * 520, x = -200 + r() * 2300, l = 40 + r() * 120 * (y - zy) / 300; R.cizgi(YOL.poly([[x, y], [x + l, y + 1]], false), 1.2 + (y - zy) / 300, .62, .35); } }
  R.kat(5, 1.1, 0); HIPO.kumTozu(R, t, 700, 1040, .6);
  // geçmiş: önde açık kâğıt yırtığı; içinde kumda oturan çocuk Theodora (kanca dili: dizKalkik + kurdele), altında yırtık kodeks sayfası parçası; ışığın dışında, bir kademe soluk
  if (kz > 0) { R.kat(6, 1.05, .6); const cx = 480, cy = 860, rw = 290 * kz, rh = 190 * kz, yol = YOL.poly(D_YIRTIK.map(([a, b]) => [cx + a * rw, cy + b * rh]));
    R.ton(yol, .9, 1, { kw: 7 }); R.klipYol(yol); R.ton(YOL.rect(cx - 400, cy - 260, 800, 520), .8, 1, { kenar: false }); R.ton(YOL.rect(cx - 400, cy - 260, 800, 90), .62, 1, { kenar: false }); for (let i = 0; i < 9; i++) R.cizgi(YOL.poly([[cx - 260 + i * 60, cy - 40 + (i % 3) * 40], [cx - 200 + i * 60, cy - 38 + (i % 3) * 40]], false), 2, .66, .6);   // uzak tribün kenarı + kum
      R.ton(YOL.poly([[cx - 110, cy + 60], [cx + 90, cy + 52], [cx + 104, cy + 92], [cx + 50, cy + 102], [cx - 104, cy + 96]]), .94, 1, { kw: 3 }); BSET.belge(R, cx - 100, cy + 58, 196, 40, { a: .6, lh: 13, tohum: 5 });   // kodeks sayfası parçası
      temasGolge(R, cx - 10, cy + 70, 70, 8); kurdele(R, dizKalkik(R, cx - 40, cy + 70, 190, 1, t, { pay: 3 }), 1); R.sis(.22, '214,198,170'); R.klipBitir(); }
}, { kiz: [190, 670, 580, 380], imparatorice: [1180, 40, 240, 290], locasi: [800, 330, 320, 180] },
  [[0, { x: 940, y: 540, z: 1.0 }], ['@kiz', { x: 945, y: 540, z: 1.0 }], ['@imparatorice', { x: 975, y: 530, z: 1.03 }, E.out3], ['@locasi', { x: 990, y: 525, z: 1.06 }, E.out3], [1, { x: 995, y: 525, z: 1.07 }]]   /* Neon v5: imparatoriçenin başı ve çocuk plan boyunca kadrajda */);
