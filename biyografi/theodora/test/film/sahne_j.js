// sahne_j.js: J. Gizli kitap, ilk yarı (P116-P128; film 477,55-533,12 sn). pf() API (ortak.js); süre, ölçek ve çapalar zaman/film.js'ten.
// Bütün üst düzey adlar J_ önekli. Çağrılan komşular: D_just, D_kisi, D_ust (sahne_d.js), G_yuru, G_DN dili (sahne_g.js), B_kizDur (sahne_b.js).
// Sabitler (cekim.md): 1 tempo, 2 VURGU (mor yalnız Theodora), 3 kit (yüz yok, el yok), 5 iki kitap (temiz ince kenarlı açık cilt / koyu ipli kodeks) + [K: Gizli] kodeks kenarı, 7 hassasiyet.
// Merkez notları (bağlayıcı): Prokopios'un iki kitabı aynı elden (P119: kâtip kesiği iki temiz cilt ile kodeksin arasında, hokkadaki kalem onun kalemi);
// P125 "başı bir anda kaybolmuş": kesik baş yok; Ön sınama 19 yedeği (kandil söner, figür karanlığa gömülür; boş tahtın üstünde dik ışık yarığı), hale yok;
// P123 gölge yalnız ölçek (boynuz, kanat yok); ses yayı yok (P124 `duyduğunu`: tanığın baş dönüşü).
'use strict';
const J_P = YOL;
const J_OKRE = 'rgb(172,136,76)';
// katmanın ton tuvaline serbest dolgu (gölge, ışık yarığı): kirli bayrağı R.ton(..., 0) ile kalkar (C_dol kopyası)
function J_dol(R, paths, renk, blur = 0, a = 1) { if (a <= .003) return; R.ton(J_P.rect(0, 0, 1, 1), .5, 0); const g = R.g(); g.save(); g.globalAlpha = clamp(a); g.fillStyle = renk; if (blur) g.filter = `blur(${blur}px)`; for (const p of (paths.l || [paths])) g.fill(p); g.restore(); }
// mum: gövde + yuvarlak dilli alev (P025 dili)
function J_mum(R, x, y, t, s = 1, o = {}) { const fl = Math.sin(t * 11) * .5 + Math.sin(t * 6.3) * .5, P = J_P;
  R.ton(P.rect(x - 22 * s, y - 220 * s, 44 * s, 220 * s), .84, 1, { kw: 3 }); R.ton(P.ell(x, y, 62 * s, 14 * s), .3, 1, { kw: 3 });
  if ((o.a ?? 1) > .02) R.ates(P.sp([[x - 18 * s, y - 224 * s], [x - 16 * s + 2 * fl, y - 254 * s], [x + 3 * fl * s, y - 274 * s], [x + 16 * s + 2 * fl, y - 254 * s], [x + 18 * s, y - 224 * s]], true, 1), .8, { kutu: [x - 22 * s, y - 280 * s, 44 * s, 60 * s], a: o.a ?? 1 }); }
// masa (koyu ahşap, damar): bütün zemin
function J_masa(R, v = .3, o = {}) { R.kat(0, o.p ?? .6, 0); R.ton(J_P.rect(-900, -700, 3700, 2500), v, 1, { kenar: false }); for (let i = 0; i < 16; i++) R.cizgi(J_P.sp([[-900, i * 100 - 260], [500, i * 100 - 246], [1600, i * 100 - 266], [2800, i * 100 - 252]], false, .7), 3, v - .08, .5); }
// temiz, ince kenarlı açık cilt (Savaşlar / Binalar): iki sayfa, ince kenar çizgileri, cilt oluğu, silik satır. o.isik 0..1 (karanlıktan ışığa), o.satir: satır görünürlüğü
function J_temiz(R, x, y, w, h, o = {}) { const P = J_P, i = o.isik ?? 1, v = lerp(.34, .9, i), rot = o.rot || 0, c = Math.cos(rot), s = Math.sin(rot), Q = (u, d) => [x + u * c - d * s, y + u * s + d * c];
  R.ton(P.poly([Q(-8, 10), Q(w + 8, 10), Q(w + 8, h + 12), Q(-8, h + 12)]), lerp(.18, .42, i), 1, { kw: 2 });   // alt blok (ince)
  for (let k = 0; k < 3; k++) R.cizgi(P.poly([Q(-6 + k * 2, h + 4 + k * 3), Q(w + 6 - k * 2, h + 4 + k * 3)], false), 1.4, lerp(.3, .7, i), .7);   // ince sayfa kenarları
  R.ton(P.sp([Q(0, 6), Q(w * .25, -4), Q(w * .5, 8), Q(w * .75, -4), Q(w, 6), Q(w, h), Q(w * .75, h - 8), Q(w * .5, h + 2), Q(w * .25, h - 8), Q(0, h)], true, .3), v, 1, { kw: 2 });   // iki sayfa
  R.cizgi(P.poly([Q(w * .5, 10), Q(w * .5, h)], false), 2, v - .22, .8);   // cilt oluğu
  const sa = o.satir ?? 1; if (sa > 0) for (let k = 0; k < 7; k++) for (const sx of [.08, .58]) { const yy = h * (.16 + k * .1); R.cizgi(P.poly([Q(w * sx, yy), Q(w * (sx + .34 - (k % 3) * .04), yy)], false), 2, v - .3, .55 * sa * i); } }
// koyu, lekeli, ipli kodeks (Gizli Tarih): o.u kapak açıklığı 0..1, o.sik ip sıkılması (darbe), o.coz ip çözülmesi 0..1, o.ic(R) açılınca iç sayfa çizimi
function J_kodeks(R, x0, y0, w, h, t, o = {}) { const P = J_P, u = o.u || 0, sk = o.sik || 0, cz = o.coz || 0;
  R.ton(P.poly([[x0 - 6, y0 + 10], [x0 + w + 6, y0 + 14], [x0 + w + 10, y0 + h + 34], [x0 - 4, y0 + h + 32]]), .2, 1, { kw: 3 });   // blok kenarı
  for (let i = 0; i < 6; i++) R.cizgi(P.poly([[x0 + w + 4, y0 + 30 + i * 6], [x0 + w + 8, y0 + h + 26 - i * 2]], false), 1.6, .5, .5);
  if (u > 0 && o.ic) o.ic(u);
  const cw = w * (1 - .78 * u), lift = 34 * u, kap = P.poly([[x0, y0], [x0 + cw, y0 - lift], [x0 + cw + 8 * u, y0 + h - lift * .4], [x0, y0 + h]]);
  R.ton(kap, lerp(.1, .15, u), 1, { kw: 4 }); { const r = rng(o.tohum || 8); for (let i = 0; i < 8; i++) R.ton(P.ell(x0 + 50 + r() * (cw - 90), y0 + 36 + r() * (h - 70), 12 + r() * 26, 9 + r() * 20, r()), .07, .7, { kenar: false }); }   // leke
  if (u > .02) R.ton(P.poly([[x0 + cw - 10, y0 - lift + 4], [x0 + cw + 8 * u, y0 - lift], [x0 + cw + 8 * u, y0 + h - lift * .4], [x0 + cw - 10, y0 + h - lift * .4]]), .34, 1, { kenar: false });
  for (let i = 0; i < 6; i++) { const yy = y0 + 30 + i * (h - 60) / 5; R.ton(P.ell(x0 + 14, yy, 6, 6), .02, 1, { kenar: false }); R.cizgi(P.poly([[x0 + 14, yy], [x0 + 3, yy + 24]], false), 4, .62, .9); }   // sırt dikişi: eğik ilmekler
  // ip: kapağı saran eğik bant; sık: bir kez daha sıkılır (bant incelir, kapak hafif çöker); coz: bant gevşeyip yana düşer
  const iy = y0 + h * .44, sq = Math.sin(clamp(sk) * Math.PI) * 34;
  if (cz < 1) { const dus = cz * 140; R.cizgi(P.sp([[x0 - 30, iy], [x0 + cw * .5, iy + 40 - sq + dus], [x0 + cw + 6, iy + 86 - lift * .6 - sq * .6 + dus * 1.4]], false, .8), 7 - sq * .15, .64, .95 * (1 - cz)); }
  const sl = Math.sin(t * 1.4) * 6, d = 1 - cz;
  R.cizgi(P.sp([[x0 - 30, iy], [x0 - 64 - 10 * sk, iy + 40 + 60 * cz + sl], [x0 - 70 - 40 * cz, iy + 90 + 120 * cz + sl * 1.5]], false, .8), 6, .64, .95);
  R.cizgi(P.sp([[x0 - 30, iy], [x0 - 70 + 10 * sk, iy - 30 + 50 * cz - sl], [x0 - 120 + 40 * d, iy - 6 + 110 * cz - sl]], false, .8), 6, .64, .95);
  R.ton(P.ell(x0 - 32, iy, (16 + 10 * sq / 34) * d + 6, (12 + 6 * sq / 34) * d + 5, .3), .58 + .2 * Math.sin(clamp(sk) * Math.PI), 1, { kw: 2 }); }   // düğüm
// Gizli Tarih kaydı [K: Gizli] çerçeve: ekrana sabit (p 0) koyu masa payı + lekeli kodeks kenarı (sol); x,y,w,h: içteki sayfa (sahne) penceresi. a: 0..1 (soldan kayarak gelir)
function J_kayit(R, t, a = 1, o = {}) { if (a <= .01) return; const d = (1 - E.out3(a)) * 260, x = (o.x ?? 150) - d, y = o.y ?? 34, w = o.w ?? 1740, h = o.h ?? 1012;
  R.kat(8, 0, .8); SAYFA.masa(R, x - (1 - a) * 300, y - (1 - a) * 200, w + (1 - a) * 900, h + (1 - a) * 400, .18);
  { const r = rng(o.tohum || 21); for (let i = 0; i < 10; i++) { const kx = r() < .5 ? x + r() * w : (r() < .5 ? x + 8 + r() * 30 : x + w - 8 - r() * 30), ky = r() < .5 ? y + 6 + r() * 26 : y + h - 6 - r() * 26; R.ton(J_P.ell(kx, ky, 8 + r() * 20, 6 + r() * 12, r()), .2, .45 * a, { kenar: false }); } }   // sayfa kenarında mürekkep lekesi
  SAYFA.kodeksKenar(R, x, y - 10, h + 20, t, { w: 150, tohum: o.tohum || 12 }); }
// kâtip (Prokopios; G_katip dili): başı açık, uzun cübbe, göğsüne yaslı kapalı yazı tahtası; kalem bu planda hokkada (filmin kalemi onun kalemi)
function J_katip(R, o) { const f = o.f || 1, a = o.a ?? 1;
  const k = KISI.yap({ cins: 'e', yas: .5, donem: '532', sac: 'kisa', x: o.x, y: o.y, boy: o.boy, f, poz: o.poz || 'dur', faz: o.faz, go: o.go, kolCik: .35, basEgim: o.basEgim ?? .08 });
  R.koyu(k.koyu, { renk: `rgba(24,19,15,${a.toFixed(3)})`, payA: a, pay: o.pay }); if (k.ic.l.length && a > .5) R.ic(k.ic, Math.max(1.4, k.boy * .004));
  const S = k.boy, [ox, oy] = k.omuz, cx = ox + f * S * .07, cy = oy + S * .15, tw = S * .12, th = S * .17, rot = -f * .18, c = Math.cos(rot), s = Math.sin(rot), Q = (u, v) => [cx + u * c - v * s, cy + u * s + v * c];
  D_ust(R, J_P.poly([Q(-tw / 2, -th / 2), Q(tw / 2, -th / 2), Q(tw / 2, th / 2), Q(-tw / 2, th / 2)]), 'rgb(150,124,88)', a);
  D_ust(R, J_P.poly([Q(-tw / 2 + 4, -th / 2 + 4), Q(tw / 2 - 4, -th / 2 + 4), Q(tw / 2 - 4, th / 2 - 4), Q(-tw / 2 + 4, th / 2 - 4)]), 'rgb(176,150,110)', a);
  return k; }
// tüy kalem (ucu ux,uy; a: açı; L: boy): SAYFA.kalem ile aynı biçim, ucu ışık alabilir
function J_kalem(R, ux, uy, o = {}) { SAYFA.kalem(R, ux, uy, { L: o.L ?? 420, a: o.a ?? -.9 }); if ((o.isik || 0) > .02) { R.isik(ux, uy - 6, 46, .6 * o.isik); D_ust(R, J_P.ell(ux + 2, uy - 6, 5, 4), 'rgb(236,206,150)', o.isik); } }
// 537 kubbesi (Ayasofya; alçak geniş kubbe + kasnak pencereleri + iki yarım kubbe + dikdörtgen gövde; haç, minare, kule yok). v: ton; isik: ışık alır (okre kenar)
function J_kubbe(R, cx, zy, s, v = .3, isik = 0) { const P = J_P, X = u => cx + u * s, Y = u => zy - u * s;
  const govde = P.rect(X(-2.3), Y(1.05), 4.6 * s, 1.1 * s), yarim = [P.P(q => { q.ellipse(X(-1.15), Y(1.05), .95 * s, .52 * s, 0, Math.PI, 0); q.closePath(); }), P.P(q => { q.ellipse(X(1.15), Y(1.05), .95 * s, .52 * s, 0, Math.PI, 0); q.closePath(); })],
    kasnak = P.rect(X(-.92), Y(1.42), 1.84 * s, .4 * s), kub = P.P(q => { q.ellipse(cx, Y(1.42), .98 * s, .62 * s, 0, Math.PI, 0); q.closePath(); });
  const vv = lerp(v, Math.min(.56, v + .16), isik); R.ton(govde, vv - .04, 1, { kw: 2 }); for (const q of yarim) R.ton(q, vv, 1, { kw: 2 }); R.ton(kasnak, vv - .06, 1, { kw: 2 }); R.ton(kub, vv + .02, 1, { kw: 2 });
  for (let i = 0; i < 9; i++) R.ton(P.rect(X(-.82 + i * .2), Y(1.36), .08 * s, .2 * s), vv - .2, 1, { kenar: false });   // kasnak pencereleri
  for (let i = 0; i < 7; i++) R.ton(P.rect(X(-2.05 + i * .62), Y(.78), .14 * s, .34 * s), vv - .18, 1, { kenar: false });
  if (isik > .02) { R.dolgu(P.P(q => { q.ellipse(cx, Y(1.42), .98 * s, .62 * s, 0, Math.PI, Math.PI * 1.5); q.lineTo(cx, Y(1.42)); q.closePath(); }), `rgba(214,170,100,${(.45 * isik).toFixed(3)})`); R.dolgu(P.P(q => { q.rect(X(-2.3), Y(1.05), 1.4 * s, 1.1 * s); }), `rgba(255,214,150,${(.3 * isik).toFixed(3)})`); } }   // ışık kubbenin sol omzunda (okre kenar; tepede halka yok)   // ışık kubbenin sol omzunda (tepede halka yok)
// pencere (P116): kemerli, ardında gök + çatı sırtı + (ortada) 537 kubbesi. o.isik pencere ışığı 0..1, o.kubbe kubbe ışığı
function J_pencere(R, t, x0, y0, x1, y1, o = {}) { const P = J_P, w = x1 - x0, h = y1 - y0, kl = P.P(q => { q.moveTo(x0, y1); q.lineTo(x0, y0 + w / 2); q.arc(x0 + w / 2, y0 + w / 2, w / 2, Math.PI, 0); q.lineTo(x1, y1); q.closePath(); }), i = o.isik || 0;
  R.kat(1, .7, 0); R.klipYol(kl); R.tonGrad(P.rect(x0 - 40, y0 - 40, w + 80, h + 80), lerp(.34, .8, i), lerp(.42, .86, i), y0, y1);
  const zy = y0 + h * .78; if (o.kubbe != null) J_kubbe(R, x0 + w * .55, zy - 6, w * .2, lerp(.26, .44, i), o.kubbe);
  E_catilar(R, x0 - 60, x1 + 60, zy, o.tohum || 5, { v: lerp(.22, .4, i), h: h * .08 }); R.ton(P.rect(x0 - 40, zy + 20, w + 80, h), lerp(.2, .36, i), 1, { kenar: false });
  R.klipBitir(); R.cizgi(kl, 14, .3, 1); R.ton(P.rect(x0 - 16, y1 - 4, w + 32, 18), .36, 1, { kw: 2 }); }
// ışık şeridi (dünya; eğik saydam bant, x ile kayar)
function J_serit(R, sx, a = .12, y0 = 160, y1 = 1200) { const g = R.g(); R.ton(J_P.rect(0, 0, 1, 1), .5, 0); g.save(); g.globalAlpha = a; g.fillStyle = 'rgb(255,240,210)'; g.beginPath(); g.moveTo(sx, y0); g.lineTo(sx + 200, y0); g.lineTo(sx + 520, y1); g.lineTo(sx + 320, y1); g.closePath(); g.fill(); g.restore(); }
// görev kuşağı: omuzdan karşı kalçaya eğik okre bant (dik çizgi yok, haç kurmaz)
function J_kusak(R, k, f, a) { if (a <= .01) return; const S = k.boy, oy = k.omuz[1], bx = k.bas[0], x1 = bx + f * S * .05, y1 = oy + S * .01, x2 = bx - f * S * .06, y2 = oy + S * .3, d = S * .008;
  D_ust(R, J_P.poly([[x1 - d, y1], [x1 + d, y1 + d * .4], [x2 + d, y2], [x2 - d, y2 - d * .4]]), J_OKRE, a); }

// gemi (P120; G–H okuması: terazi okunmasın): asimetrik gövde (pruva kalkık, sivri; kıç küt), su çizgisi, dik direk, kıça yakın alçak / pruvaya yüksek eğik seren (direğe üst üçte birinden, ortadan değil),
// serende kalın koyu sarılı yelken kütlesi; k (0..1): yelken açılıp rüzgârla kabarır (üçgen latin yelken); direkten pruva ve kıça iki halat
function J_gemi(R, x, y, s, t, f = 1, k = 0) {   /* gemi birleştirmesi (13 Aralık): tek çizim G_gemi (sahne_g.js); açık latin yelken, `tarihi`de kabarır. Eski J_gemi: yapim_turlari/eski_gemi/ */
  G_gemi(R, x, y, s * 36, t, { f, pay: 2, yelken: .7 + .3 * k, suV: .62 }); }   /* su çizgisi */

// küçük sahne resmi (P023'ün sahnesi, kodeks sayfasında küçük resim: figürsüz): arka perde, iki kanat, saçak, rampa ışıkları; x,y sol üst, w genişlik (h = .62 w)
function J_sahneMini(R, t, x, y, w, o = {}) { const P = J_P, h = w * .62, s = w / 1420, X = v => x + v * s, Y = v => y + v * s, sw = Math.sin(t * 1.1) * 6 * s;
  R.ton(P.rect(x - 8, y - 8, w + 16, h + 16), .2, 1, { kw: 2 });   // resim çerçevesi (koyu)
  R.ton(P.rect(x, y, w, h), .12, 1, { kenar: false });
  R.ton(P.rect(X(80), Y(90), 1260 * s, 620 * s), .42, 1, { kenar: false }); for (let i = 0; i < 18; i++) R.cizgi(P.poly([[X(110 + i * 68), Y(96)], [X(110 + i * 68) + sw * Math.sin(i), Y(700)]], false), 2, .32, .6);
  R.ton(P.rect(x, Y(700), w, h - 700 * s), .44, 1, { kenar: false }); for (let i = 0; i < 12; i++) R.ton(P.ell(X(120 + i * 108), Y(712), 16 * s, 7 * s), .9, 1, { kenar: false });
  for (const [x0, sg] of [[40, 1], [1380, -1]]) R.ton(P.sp([[X(x0), Y(40)], [X(x0 + sg * 250), Y(40)], [X(x0 + sg * 250) + sw, Y(400)], [X(x0 + sg * 230) + sw * 1.4, Y(700)], [X(x0), Y(700)]], true, .5), .3, 1, { kw: 2 });
  R.ton(P.rect(x, y, w, 70 * s), .26, 1, { kenar: false }); for (let i = 0; i < 20; i++) R.ton(P.ell(X(55 + i * 70), Y(84), 18 * s, 14 * s), .3, 1, { kenar: false }); }   /* saçak: yuvarlak püsküller (diş okunmasın) */
// mürekkep lekesi (karalama): merkez cx,cy, u 0..1 yayılma; düzensiz kenar, çevresinde birkaç küçük damla (kırmızı yok)
function J_leke(R, cx, cy, r0, u, tohum = 5) { if (u <= 0) return; const P = J_P, r = rng(tohum), n = 18, pts = [], R0 = r0 * (.15 + .85 * u);
  for (let i = 0; i < n; i++) { const a = i / n * TAU, k = .7 + r() * .5; pts.push([cx + Math.cos(a) * R0 * k * 1.2, cy + Math.sin(a) * R0 * k * .9]); }
  R.ton(P.sp(pts, true, .9), .08, .92, { kenar: false }); for (let i = 0; i < 7; i++) { const a = r() * TAU, d = R0 * (1.05 + r() * .35); R.ton(P.ell(cx + Math.cos(a) * d * 1.2, cy + Math.sin(a) * d * .9, (6 + r() * 16) * u, (5 + r() * 12) * u), .08, .9, { kenar: false }); } }
// kenar notu: kısa, eğik, okunmaz satırlar (u: düşüş ilerlemesi)
function J_kenarNot(R, x, y, u, tohum = 3) { if (u <= 0) return; const r = rng(tohum), d = (1 - E.out2(u)) * -40;
  for (let k = 0; k < 5; k++) { const pts = [], w = 80 + r() * 60, yy = y + k * 30 + d, sl = -.18 - r() * .1; for (let xx = 0; xx < w; xx += 6) pts.push([x + xx, yy + xx * sl + Math.sin(xx * .3 + k) * 3]); R.cizgi(J_P.sp(pts, false, .6), 4, .08, clamp(u * 3)); } }

// ═══ P116 (477,55; 6,56 sn) orta → geniş (P116 + P117): Theodora pencerenin önünde (diz üstü; diadem, uzun VURGU manto, geniş yaka); perde kıpırdar. `yıl`da orta pencerede uzak 537 kubbesi ışık alır;
// kamera salona geri çekilir; `üç`te üç yüksek pencere birlikte ışık alır, salon aydınlanır; `memurlar`da memurlar küme hâlinde soldan yürüyerek girer (sıra değil); `göreve` (çapa atıldı) küme durur, kuşaklar ışık alır ═══
const J_PEN = [[470, 650], [870, 1050], [1270, 1450]], J_PY = [210, 730];
const J_MEM = [{ a: 60, b: 455, y: 948, boy: 418, yas: .45 }, { a: -60, b: 640, y: 884, boy: 368, yas: .5 }, { a: 150, b: 735, y: 930, boy: 410, yas: .4 }, { a: -150, b: 285, y: 906, boy: 384, yas: .45, don: 1 }, { a: -10, b: 905, y: 962, boy: 430, yas: .35 }];   /* Carbon (16 Aralık): düzgün sıra + belden eğilen (yaşlı duruşu) okunuyordu; yaş düşük (dik gövde), derinlik ve aralık düzensiz, soldaki durunca yarım döner */
pf('P116', (R, st) => { const t = st.t, lt = t - st.at, yi = ey(st, 'yil', .5, E.out2), uc = ey(st, 'uc', .5, E.out2), me = ey(st, 'memurlar', 1.1, E.out2), M = E_(st, 'memurlar') - st.at, gv = E.out2(clamp((lt - (M + .55)) / .4));
  R.havuz(lerp(1100, 960, uc), 460, lerp(820, 1500, uc), { kar: lerp(.62, .3, uc), isi: .12, renk: '255,226,180' }); R.kenarIsik({ katlar: [4], d: 3, r: 900, a: .3 + .3 * uc, x: 960, y: 420 });
  R.kat(0, .7, 0); BIZANS.oda(R, t, { zy: 900, tohum: 11 });
  for (const [i, [a, b]] of J_PEN.entries()) J_pencere(R, t, a, J_PY[0], b, J_PY[1], { isik: uc, kubbe: i === 1 ? yi : null, tohum: 5 + i });
  R.kat(1, .7, 0); J_serit(R, 250 + lt * 60, .1 + .08 * uc); if (uc > 0) for (const [a, b] of J_PEN) R.isik((a + b) / 2, 520, 420, .3 * uc);
  R.kat(2, .85, .5); BIZANS.perde(R, 760, 860, 200, 880, t, { bag: 790, v: .64 }); BIZANS.sutun(R, 1160 + 200, 905, 190, 70, { v: .5 });
  // memurlar: küme (sıra değil), soldan girer; dağınık boylar, farklı adım fazı; `göreve`de durur, omuzdan inen kuşak ışık alır
  R.kat(3, 1, .7); for (const [i, m] of J_MEM.entries()) { const u = clamp(me * 1.12 - i * .03), w = G_yuru(m.a, m.b, u, m.boy); const k = D_kisi(R, { ...DAN, yas: m.yas, ...w, y: m.y, boy: m.boy, f: m.don && u >= 1 && gv > .5 ? -1 : 1, basEgim: .02 + .02 * Math.sin(t * 1.3 + i) }, { pay: 4 }); J_kusak(R, k, 1, gv * (.5 + .25 * uc)); }
  R.kat(4, 1, .8); theo(R, { x: 1162, y: 905, boy: 640, f: -1, poz: 'dur', ruzgar: .12 * Math.sin(t * .9), basEgim: .04 + .025 * Math.sin(t * .7) }, 1, true);
}, { yil: [920, 480, 160, 120], uc: [440, 240, 1050, 300], memurlar: [140, 500, 560, 420] },
  [[0, { x: 1080, y: 470, z: 1.48 }], ['@yil', { x: 1072, y: 470, z: 1.52 }, E.lin], [.24, { x: 1068, y: 470, z: 1.54 }, E.lin], [.36, { x: 960, y: 540, z: 1.0 }, E.io2], [1, { x: 960, y: 540, z: 1.03 }, E.lin]]);

// ═══ P118 (484,11; 5,98 sn) yakın: Novella 8'in yemin metni (okunmaz satırlar), kâğıt masada; mum ışığı kayıyor. Kayıt yok (belge olgu). `yemini`nde akan yazı satırı sayfaya kendini yazar (üst);
// `Jüstinyen`de satırdaki ilk ad yeri ışık alır (orta sol); `Theodora`da ikinci ad yeri ışık alır (orta sağ) ═══
pf('P118', (R, st) => { const t = st.t, lt = t - st.at, ye = clamp((t - E_(st, 'yemini')) / 2.2), ju = ey(st, 'justinyen', .4, E.out2), th = ey(st, 'theodora', .4, E.out2), fl = Math.sin(t * 9) * .5 + Math.sin(t * 5.3) * .5;
  R.palet('krem'); R.havuz(lerp(560, 1300, clamp(lt / 6)), 420, 1250, { kar: .42, isi: .16, renk: '255,214,160', parla: { x: 300, y: 200, r: 160, a: .2 + .04 * fl } });
  J_masa(R, .26); R.kat(1, .85, .6); R.ton(J_P.poly([[250, 120], [1680, 100], [1700, 1000], [230, 1020]]), .2, .5, { kenar: false });
  R.kat(2, 1, .7); R.klipYol(J_P.poly([[240, 96], [1680, 80], [1700, 990], [224, 1004]])); SAYFA.zemin(R, 200, 60, 1540, 960, 1, { v: .86, tohum: 23 }); R.klipBitir();
  R.cizgi(J_P.poly([[240, 96], [1680, 80], [1700, 990], [224, 1004]]), 3, .52, .7);
  // satırlar (okunmaz): yemin metni; ad yerleri orta satırda iki koyu sözcük öbeği
  R.kat(3, 1, 0); for (let k = 0; k < 9; k++) { if (k === 4) continue; SAYFA.satir(R, 330, 300 + k * 70, 1180 - (k * 137 % 260), 1, .32); }
  SAYFA.satir(R, 330, 230, 1180, ye, .14);   // akan yazı (üst)
  { const g = R.g(), px = 50, yy = 586, F = `600 ${px}px "Cormorant Garamond"`; g.save(); g.font = F; g.letterSpacing = '0px';
    const par = [trBuyuk('Efendilerimiz '), trBuyuk('Jüstinyen'), trBuyuk(' ve karısı '), trBuyuk('Theodora')], ws = par.map(p => g.measureText(p).width); g.restore();
    let x = 965 - ws.reduce((a, b) => a + b, 0) / 2; const xs = ws.map(w => { const a = x; x += w; return a; }), isk = [0, ju, 0, th];
    for (let k = 0; k < 4; k++) { const a = isk[k], cx = xs[k] + ws[k] / 2; if (a > .01) { R.isik(cx, yy, ws[k] * .8, .55 * a); R.dolgu(J_P.ell(cx, yy, ws[k] * .62, 40), `rgba(255,236,190,${(.55 * a).toFixed(3)})`); }
      R.yazi(par[k], xs[k], yy, px, lerp(.2, .08, a), { font: F, align: 'left' }); } }   /* vurgulanan satır gerçek harfle (belge yazısı); iki ad ayrı ayrı parlar */
  R.kat(5, 1.1, .7); if (ye > 0 && ye < 1) SAYFA.kalem(R, 330 + 1180 * ye, 226, { L: 380, a: -.95 });
}, { yemini: [330, 180, 460, 80], justinyen: [700, 540, 270, 90], theodora: [1250, 540, 260, 90] },
  [[0, { x: 880, y: 520, z: 1.12 }], [1, { x: 1040, y: 520, z: 1.16 }, E.lin]]);

// ═══ P119 (490,09; 3,85 sn) ayrıntı: açık masa, mum titriyor; gölgede üç kitap ve aralarında kâtibin kesiği (Prokopios, G_katip dili). `üç`te üç kitap karanlıktan ışığa:
// solda iki temiz, ince kenarlı açık cilt, sağda koyu, lekeli, ipli kodeks; `yazıyor` (çapa atıldı) hokkadaki tüy kalem kendiliğinden kalkar, ucu ışık alır; `herkes`te iki açık cilt öne kayar ═══
pf('P119', (R, st) => { const t = st.t, lt = t - st.at, uc = ey(st, 'uc', .5, E.out2), Y = E.out3(clamp((lt - 1.31) / .5)), he = ey(st, 'herkes', .5, E.out2);
  R.havuz(lerp(1500, 960, uc), 440, lerp(700, 1500, uc), { kar: lerp(.74, .4, uc), isi: .22, renk: '255,206,146', parla: { x: 1600, y: 300, r: 90, a: .4 } }); R.kenarIsik({ katlar: [3, 4], d: 4, r: 1300, a: .7, x: 1600, y: 300 });
  J_masa(R, .3);
  R.kat(2, .95, .8); J_temiz(R, 160 - 30 * he, 470 + 40 * he, 560, 300, { isik: uc, rot: -.06 }); J_temiz(R, 300 - 50 * he, 620 + 70 * he, 600, 320, { isik: uc, rot: .04 });
  J_kodeks(R, 1290, 520, 430, 330, t, { tohum: 8 });
  R.kat(3, 1, .8); { const g = R.g(); } J_katip(R, { x: 960, y: 880, boy: 420, f: 1, basEgim: .1 + .02 * Math.sin(t * 1.2), a: lerp(.6, 1, uc), pay: 4 });
  // hokka + tüy kalem (kâtibin kalemi): `yazıyor`da kendiliğinden kalkar
  R.ton(J_P.ell(1125, 860, 40, 12), .1, 1, { kw: 2 }); R.ton(J_P.rect(1088, 800, 74, 60), .12, 1, { kw: 2 }); R.ton(J_P.ell(1125, 800, 37, 10), .06, 1, { kenar: false });
  J_kalem(R, 1118 + 20 * Y, 830 - 150 * Y, { L: 300, a: lerp(-1.3, -1.05, Y), isik: Y });
  R.kat(5, 1.05, .8); J_mum(R, 1610, 600, t, .9);
  // karanlık örtü: üç kitap gölgede; `üç`te kalkar
  R.kat(6, 1, 0); J_dol(R, J_P.rect(-400, -300, 2700, 1700), 'rgb(28,20,14)', 0, .55 * (1 - uc));
}, { uc: [200, 470, 1450, 420], herkes: [150, 600, 700, 400] },
  [[0, { x: 940, y: 600, z: 1.02 }], [1, { x: 920, y: 620, z: 1.1 }, E.lin]]);

// ═══ P120 (493,94; 6,41 sn) geniş: gündüz başkent, ortada 537 kubbesi, limanda gemiler, saray penceresi boş. `tarihi`nde limandaki yelkenler kabarır (alt); `binalar`da kubbe ve çevresi ışık alır (orta);
// `İkisinde` karenin iki yanından iki temiz cilt kenarı girer, şehri çerçeveler; `övülüyor`da sağ cildin sayfasında küçük, ayakta VURGU mantolu portre kesiği ışık alır (yüzsüz) ═══
pf('P120', (R, st) => { const t = st.t, ta = ey(st, 'tarihi', .5, E.lin), bi = ey(st, 'binalar', .5, E.out2), ik = ey(st, 'ikisinde', .32, E.out3), ov = ey(st, 'ovuluyor', .45, E.out2), P = J_P;
  R.havuz(lerp(900, 980, bi), 380, 1700, { kar: .22, isi: .08, renk: '255,232,196' });
  R.kat(0, .3, 0); R.tonGrad(P.rect(-700, -500, 3300, 1300), .66, .84, -100, 640);
  R.kat(1, .5, .3); E_catilar(R, -400, 2400, 560, 31, { v: .58, h: 40 }); R.sis(.25, '220,206,180');
  R.kat(2, .7, .5); J_kubbe(R, 960, 600, 120, lerp(.36, .42, bi), bi);
  E_catilar(R, -400, 700, 640, 33, { v: lerp(.36, .5, bi * .6), h: 70 }); E_catilar(R, 1220, 2400, 640, 35, { v: lerp(.36, .5, bi * .6), h: 70 });
  if (bi > 0) R.isik(960, 520, 520, .3 * bi);
  // saray (sağ): kademeli kütle, kemerli boş pencere (ışıklı, içi boş)
  R.ton(P.rect(1280, 470, 380, 190), .34, 1, { kw: 3 }); R.ton(P.rect(1320, 420, 300, 54), .3, 1, { kw: 2 });
  for (let i = 0; i < 5; i++) { const x = 1300 + i * 70; R.ton(P.P(q => { q.moveTo(x, 630); q.lineTo(x, 560); q.arc(x + 16, 560, 16, Math.PI, 0); q.lineTo(x + 32, 630); q.closePath(); }), i === 2 ? .82 : .2, 1, { kenar: false }); }
  // liman: su + gemiler (yelken kabarır)
  R.kat(3, .9, .5); R.tonGrad(P.rect(-700, 660, 3300, 700), .5, .36, 660, 1080); R.ton(P.rect(-700, 652, 3300, 14), .3, 1, { kenar: false });
  for (let i = 0; i < 14; i++) { const x = (i * 173 + t * 20) % 2200 - 140, y = 720 + (i % 4) * 70; R.cizgi(P.sp([[x - 30, y], [x - 10, y - 6], [x + 10, y], [x + 30, y - 6]], false, .8), 2, .62, .5); }
  for (const [gx, gy, gs, gf, ph] of [[460, 790, .8, 1, 0], [820, 850, 1.05, -1, .4], [1380, 820, .9, 1, .8]]) J_gemi(R, gx, gy, gs, t + ph, gf, ta);
  // iki temiz cilt kenarı (Savaşlar, Binalar): iki yandan girer, şehri çerçeveler (ekrana sabit)
  R.kat(6, 0, .8); const dx = (1 - ik) * 420;
  for (const [x0, yon] of [[-dx, -1], [1920 - 330 + dx, 1]]) { if (ik <= 0) break; const w = 330, kx = yon < 0 ? x0 + w : x0;
    R.ton(P.rect(x0, -20, w, 1120), .9, 1, { kw: 3 }); for (let k = 0; k < 4; k++) R.cizgi(P.poly([[kx + yon * (-6 - k * 4), -20], [kx + yon * (-6 - k * 4), 1100]], false), 1.4, .62, .7);   // ince sayfa kenarları
    for (let k = 0; k < 9; k++) R.cizgi(P.poly([[x0 + 50, 120 + k * 64], [x0 + w - 60 - (k % 3) * 30, 120 + k * 64]], false), 2, .6, k > 2 && k < 7 && yon > 0 ? .15 : .5); }
  if (ik > 0) { const x0 = 1920 - 330 + dx, cx = x0 + 165; R.kat(7, 0, .6); R.ton(P.rect(cx - 90, 330, 180, 360), lerp(.8, .9, ov), 1, { kw: 2 });
    theo(R, { x: cx, y: 670, boy: 320, f: -1, poz: 'dur' }, lerp(.2, 1, ov), true); if (ov > 0) R.isik(cx, 470, 220, .45 * ov);
    J_dol(R, P.rect(cx - 92, 328, 184, 364), 'rgb(70,54,38)', 0, .62 * (1 - ov)); }
}, { tarihi: [700, 540, 300, 320], binalar: [780, 380, 380, 220], ikisinde: [0, 0, 1920, 1080], ovuluyor: [1660, 330, 200, 360] },
  [[0, { x: 960, y: 600, z: 1.06 }], ['@binalar-0.6', { x: 960, y: 560, z: 1.07 }, E.lin], ['@ikisinde-0.5', { x: 960, y: 548, z: 1.08 }, E.lin], [1, { x: 960, y: 530, z: 1.08 }, E.lin]]);

// ═══ P121 (500,35; 4,83 sn) ayrıntı: koyu ipli kodeks (P025'teki), mum ışığı. `yayımlamıyor`da ip bir kez daha sıkılır (sol); `kızı`nda ip çözülür, kapak açılır: sayfada üç kızın kâğıt kesikleri (P020 düzeni; orta);
// `anlatan` (çapa atıldı) ortancanın altındaki yırtık sayfa parçası ışık alır (alt); `kitap`ta kodeksin lekeli kenarı kareyi çerçeveler: Gizli Tarih kaydı başlar (P129'a dek) ═══
pf('P121', (R, st) => { const t = st.t, lt = t - st.at, ya = clamp((t - E_(st, 'yayimlamiyor')) / .5), ki = ey(st, 'kizi', .5, E.out3), an = E.out2(clamp((lt - 3.03) / .4)), kt = ey(st, 'kitap', .5, E.out3), fl = Math.sin(t * 11) * .5 + Math.sin(t * 6.3) * .5;
  R.havuz(lerp(1500, 1000, ki), 420, lerp(1000, 1300, ki), { kar: .6, isi: .28, renk: '255,204,140', parla: { x: 1640, y: 300, r: 90, a: .5 + .08 * fl } }); R.kenarIsik({ katlar: [3, 4], d: 4, r: 1300, a: .8, x: 1640, y: 300 });
  J_masa(R, .44); const x0 = 560, y0 = 250, w = 760, h = 560;
  R.kat(2, .9, .9); J_kodeks(R, x0, y0, w, h, t, { u: ki, sik: ya, coz: ki, tohum: 8, ic: u => { R.kat(3, .9, .6); const sp = J_P.rect(x0 + 10, y0 + 8, w - 16, h - 6); R.klipYol(sp); SAYFA.zemin(R, x0, y0, w, h, 1, { tohum: 31, v: .84 }); R.klipBitir();
    const cx = x0 + w * .58, gy = y0 + h * .8;
    R.ton(J_P.poly([[cx - 120, gy + 6], [cx + 96, gy], [cx + 110, gy + 44], [cx + 40, gy + 52], [cx - 112, gy + 48]]), lerp(.62, .94, an), 1, { kw: 3 }); BSET.belge(R, cx - 110, gy + 4, 210, 40, { a: .5, lh: 13, tohum: 5 }); if (an > 0) R.isik(cx, gy + 26, 150, .5 * an);   // yırtık sayfa parçası (ortancanın altında)
    R.kat(4, .9, .8); R.kisi({ ...KIZ, x: cx - 210, y: gy + .3 * 220 * .6, boy: 220, f: 1, poz: 'otur', golge: false, oturak: false }); dizKarin(R, cx + 200, gy + 2, 160, -1, t); B_kizDur(R, { x: cx, y: gy + 2, boy: 300, f: -1, poz: 'dur', kurd: 1.5 }); } });
  R.kat(5, 1.05, .8); J_mum(R, 1640, 640, t, .95);
  J_kayit(R, t, kt);
}, { yayimlamiyor: [300, 480, 360, 220], kizi: [820, 300, 500, 500], kitap: [0, 0, 300, 1080] },
  [[0, { x: 940, y: 540, z: 1.02 }], ['@kizi', { x: 950, y: 540, z: 1.06 }, E.lin], [1, { x: 960, y: 540, z: 1.1 }, E.lin]]);

// ═══ P122 (505,18; 4,13 sn) orta: kodeks kenarı çerçeve; içinde BİZANS oda, tahtın önünde ayakta Jüstinyen ve Theodora (sayfaya yapıştırılmış kesikler). `kitapta` (çapa atıldı) sağ kenardaki
// tüy kalem ucu satır çeker; `ona` (Prokopios'a göre): kalemin gölgesi sahneye düşer, Theodora'nın manto kenarı koyulaşır (sağ); `birçok`ta çevredeki saraylılar başlarını ikisine çevirir (arka) ═══
const J_SAR = [[300, 760, 340, 1], [430, 742, 320, 1], [1420, 756, 336, -1], [1560, 740, 318, -1]];
pf('P122', (R, st) => { const t = st.t, lt = t - st.at, ki = E.out2(clamp((lt - .34) / 1.4)), on = ey(st, 'ona', .45, E.out2), bc = ey(st, 'bircok', .3, E.out2);
  R.havuz(900, 440, 1200, { kar: .44, isi: .1, renk: '255,224,180' });
  R.kat(0, .7, 0); BIZANS.oda(R, t, { zy: 880, tohum: 9 }); J_serit(R, 400 + lt * 50, .1);
  R.kat(1, .85, .5); { const S = 380, oy = 880 - .3 * S * KISI.yt('boyK', JUST.yas) + 10; BIZANS.taht(R, 960, 880, .7, oy - 40, 1); }
  // saraylılar (arka, iki yanda dağınık): `birçok`ta başlar ikisine döner
  R.kat(2, .95, .6); for (const [i, [x, y, b, f]] of J_SAR.entries()) { const don = bc > .5 - i * .06; D_kisi(R, { ...DAN, yas: .55 + i * .08, x, y, boy: b, f: don ? f : -f, poz: 'dur', basEgim: don ? .02 : .12 + .03 * Math.sin(t + i) }, { pay: 5, payA: .5 }); }
  // Jüstinyen ve Theodora: kesik (kalın pay = sayfaya yapıştırılmış)
  R.kat(3, 1, .8); D_just(R, { x: 820, y: 880, boy: 470, f: 1, poz: 'dur', basEgim: .04, ruzgar: .05 * Math.sin(t) });
  theo(R, { x: 1090, y: 880, boy: 440, f: -1, poz: 'dur', ruzgar: .1 * Math.sin(t * .9), basEgim: .05 }, 1, true);
  if (on > 0) J_dol(R, J_P.sp([[1080, 560], [1180, 520], [1240, 900], [1110, 900]], true, .6), 'rgb(26,18,12)', 14, .55 * on);   // manto kenarı koyulaşır (kalemin gölgesi)
  // sağ kenar payında kalem (kâtibin kalemi): satır çeker; `ona`da gölgesi sahneye uzar
  R.kat(6, 1, 0); if (on > 0) J_dol(R, J_P.poly([[1580, 250], [1620, 270], [1210, 900 - 120 * (1 - on)], [1150, 880 - 120 * (1 - on)]]), 'rgb(30,20,14)', 18, .35 * on);
  R.kat(7, 1, .9); SAYFA.satir(R, 1440, 250, 140 * ki, 1, .16); J_kalem(R, 1580 + 0 * ki - 140 * (1 - ki), 250, { L: 300, a: -.75 });
  J_kayit(R, t, 1, { x: 150, y: 40, w: 1700, h: 1000 });
}, { ona: [1060, 480, 200, 440], bircok: [260, 440, 1400, 160] },
  [[0, { x: 960, y: 560, z: 1.0 }], [1, { x: 960, y: 560, z: 1.05 }, E.lin]]);

// ═══ P123 (509,31; 4,33 sn) yakın: kayıt sürer. Duvarda iki kesiğin gölgeleri (alttaki iki küçük kesik: Jüstinyen, Theodora; mum önde altta). `insan`da gölgeler irileşir (boynuz, kanat yok; yalnız ölçek);
// `iblisti`de gölgeler kodeksin lekeli kenarına kadar yayılır (bütün kare). Işık soldan aşağıdan; kamera ilk saniyeden çok yavaş iter ═══
pf('P123', (R, st) => { const t = st.t, ins = ey(st, 'insan', .5, E.out2), ib = ey(st, 'iblisti', .6, E.out2), fl = Math.sin(t * 9) * .5 + Math.sin(t * 5.1) * .5;
  R.havuz(420, 860, 1100, { kar: .52, isi: .2, renk: '255,206,146', parla: { x: 420, y: 860, r: 80, a: .5 } });
  R.kat(0, .8, 0); BIZANS.oda(R, t, { zy: 980, tohum: 13 });
  // gölgeler: aynı siluet, büyür (ölçek) ve kayar; kenarı yumuşak, koyu saydam
  // donuk düzeltmesi (16 Aralık): `insan`dan sonra gölgeler durmaz; `iblisti`ye dek yavaşça büyümeyi sürdürür ve mumla ağır ağır yana salınır (son ölçek aynı: 3,45)
  const lt = t - st.at, cr = E.io2(clamp((lt - 1.2) / 2.1)), sw = 34 * ins * Math.sin(lt * 1.7) * (1 - ib);
  R.kat(1, .85, 0); const sc = 1.25 + .7 * ins + .45 * cr + 1.05 * ib, A = .5 + .15 * ins + .2 * ib;
  for (const [x, b, J] of [[900, 300, true], [1120, 286, false]]) { const gx = 420 + (x - 420) * (1 + .35 * (sc - 1)) + sw, gy = 980 + 40 * (sc - 1);
    const k = KISI.yap(J ? { ...JUST, x: gx, y: gy, boy: b * sc, f: 1, poz: 'dur' } : { ...THEO, sapka: 'tac532', x: gx, y: gy, boy: b * sc, f: -1, poz: 'dur' }); J_dol(R, k.koyu, 'rgb(34,24,16)', 8 + 10 * ib, A); }
  if (ib > 0) J_dol(R, J_P.rect(-300, -300, 2500, 1700), 'rgb(30,22,14)', 0, .4 * ib);
  // iki küçük kesik (altta; sayfaya yapıştırılmış)
  R.kat(3, 1, .8); D_just(R, { x: 900, y: 980, boy: 300, f: 1, poz: 'dur', basEgim: .04 }); theo(R, { x: 1120, y: 980, boy: 286, f: -1, poz: 'dur', ruzgar: .08 * Math.sin(t) }, 1, true);
  R.kat(4, 1.1, .8); J_mum(R, 420, 1080, t, .8);
  J_kayit(R, t, 1);
}, { insan: [1000, 100, 700, 700], iblisti: [300, 60, 1500, 300] },
  [[0, { x: 1000, y: 560, z: 1.0 }], [1, { x: 1010, y: 530, z: 1.12 }, E.lin]]);

// ═══ P124 (513,64; 3,49 sn) ayrıntı: kayıt sürer. Kodeks sayfasında kemer aralığında küçük tanık kesiği; kalem gölgesi kayıyor. `duyduğunu`da tanık başını sesin yönüne çevirir
// (ses yayı yok: merkez kararı); `gece`de sayfanın bu bölümüne koyu gölge kâğıdı kayar (üst). Işık sağ üstten (P123'ten ayrı yön) ═══
pf('P124', (R, st) => { const t = st.t, lt = t - st.at, du = ey(st, 'duydugunu', .3, E.out2), ge = ey(st, 'gece', .7, E.out2);
  R.palet('krem'); R.havuz(1300, 300, 1300, { kar: .36, isi: .12, renk: '255,226,180' });
  R.kat(0, .8, 0); SAYFA.zemin(R, -200, -200, 2320, 1480, 1, { v: .84, tohum: 41 });
  R.kat(1, .9, .3); for (let i = 0; i < 11; i++) SAYFA.satir(R, 1260, 180 + i * 62, 340 - (i * 57 % 140), 1, .32);
  // kemer aralığı: kesik kemer çerçevesi (koyu), içi sayfa
  R.kat(2, 1, .7); const ax = 420, ay = 260, aw = 560, ah = 640, kemer = J_P.P(q => { q.moveTo(ax, ay + ah); q.lineTo(ax + aw, ay + ah); q.lineTo(ax + aw, ay + aw / 2); q.arc(ax + aw / 2, ay + aw / 2, aw / 2, 0, Math.PI, true); q.closePath(); });
  R.ton(J_P.P(q => { q.rect(ax - 60, ay - 50, aw + 480, ah + 70); }), .5, 1, { kw: 4 }); R.cizgi(J_P.poly([[ax - 60, ay + ah - 260], [ax + aw + 420, ay + ah - 260]], false), 3, .38, .6);   /* duvar (taş tonu, açık) */
  R.ton(kemer, .14, 1, { kw: 4 }); R.cizgi(kemer, 10, .34, .9);   /* kemer aralığı içi koyu: başın arkasında açık yay yok */
  R.ton(J_P.rect(ax - 60, ay + ah - 20, aw + 480, 40), .4, 1, { kenar: false });
  /* tanık: kemerin sağında, duvarın önünde, gövdesinin yarısı kemer sövesinin arkasında; aralıktan içeri bakar, `duyduğunu`da başını sesin yönüne (sağa) çevirir */
  R.kat(3, 1, .8); { const don = du > .5; D_kisi(R, { ...DAN, yas: .66, x: ax + aw + 70 + 22 * du, y: ay + ah - 20, boy: 380, f: don ? 1 : -1, poz: 'dur', basEgim: don ? -.06 : .1 }, { pay: 4 }); }
  R.kat(4, 1, .8); R.ton(J_P.rect(ax + aw - 6, ay + aw / 2 - 40, 58, ah - aw / 2 + 20), .42, 1, { kw: 3 });   /* kemer sövesi (önde): tanığın arka yarısını örter */
  // kalem gölgesi kayıyor (sağ üstten)
  R.kat(5, 1, 0); { const sx = 1500 - lt * 90; J_dol(R, J_P.poly([[sx, -100], [sx + 50, -90], [sx - 360, 700], [sx - 390, 690]]), 'rgb(40,28,18)', 20, .22); }
  if (ge > 0) { R.kat(6, 1.02, .6); const yy = lerp(-760, 0, ge); R.ton(J_P.sp([[-300, yy - 300], [2200, yy - 300], [2200, yy + 520], [1400, yy + 570], [600, yy + 540], [-300, yy + 580]], true, .7), .12, .62, { kw: 4 }); }   // gölge kâğıdı (gece)
  J_kayit(R, t, 1, { tohum: 14 });
}, { duydugunu: [1000, 460, 200, 170], gece: [300, 40, 1400, 260] },
  [[0, { x: 900, y: 540, z: 1.0 }], [1, { x: 880, y: 520, z: 1.07 }, E.lin]]);

// ═══ P125 (517,13; 5,98 sn) geniş: kayıt sürer. Kodeks kenarı çerçeve; gece saray koridoru, solda taht, sağda duvar nişinde kandil; tahtta oturan imparator. `kalkıp`ta kalkıp koridorda yürür (orta);
// `başı`nda koridorun ışıksız kesimine yaklaşır, kandil alevi yana yatar (sağ); `kaybolmuş`ta (Ön sınama 19 yedeği) kandil söner, figür karanlığa gömülür; boş tahtın üstünde dik ışık yarığı kalır
// (hale yok: yatay halka ya da yay yok); `yerine`de kandil yeniden yanar, figür bütün görünür ═══
const J_TX = 430, J_KX = 1420;
pf('P125', (R, st) => { const t = st.t, lt = t - st.at, ka = ey(st, 'kalkip', .35, E.out2), K = E_(st, 'kalkip') - st.at, ba = ey(st, 'basi', .4, E.out2), kb = ey(st, 'kaybolmus', .45, E.out2), ye = ey(st, 'yerine', .4, E.out2);
  const KB = E_(st, 'kaybolmus') - st.at, son = ey(st, 'kaybolmus', .3, E.out2) * (1 - ey(st, 'yerine', .3, E.out2)), oda = kb * (1 - E.io2(clamp((lt - KB - .8) / .4))), yat = ba * (1 - kb) * 1.15 + ye * .1, P = J_P;
  R.palet('gece'); R.havuz(J_KX, 420, lerp(1500, 1150, oda), { kar: lerp(.5, .66, oda), isi: .2, renk: '255,190,110' });
  R.kat(0, .8, 0); BIZANS.oda(R, t, { zy: 880, tohum: 17 });
  // koridor: sağa doğru kararan kesim (kandilin ötesi)
  R.dolgu(P.rect(1000, -200, 1300, 1400), g => { const gr = g.createLinearGradient(1000, 0, 1900, 0); gr.addColorStop(0, 'rgba(10,8,10,0)'); gr.addColorStop(1, 'rgba(10,8,10,.6)'); return gr; });
  // niş + kandil (yan nişte; kemerin ortasında asılı değil)
  R.kat(1, .85, .5); R.ton(P.P(q => { q.moveTo(J_KX - 70, 560); q.lineTo(J_KX - 70, 440); q.arc(J_KX, 440, 70, Math.PI, 0); q.lineTo(J_KX + 70, 560); q.closePath(); }), .22, 1, { kw: 3 });
  R.ton(P.P(q => { q.moveTo(J_KX - 36, 556); q.lineTo(J_KX + 36, 556); q.lineTo(J_KX + 24, 532); q.lineTo(J_KX - 24, 532); q.closePath(); }), .46, 1, { kw: 2 });
  { const fl = Math.sin(t * 10) * .4, a = 1 - .5 * oda, cx = J_KX + 14, cy = 530, L = 40, an = yat + .1 * fl; if (a > .02) { R.ates(P.sp([[cx - 7, cy], [cx + Math.sin(an) * L * .5 - 4, cy - Math.cos(an) * L * .55], [cx + Math.sin(an) * L, cy - Math.cos(an) * L], [cx + Math.sin(an) * L * .45 + 5, cy - Math.cos(an) * L * .5], [cx + 7, cy]], true, .9), .8, { a });
    R.isik(cx + 30 * yat, cy - 20, 300 + 120 * ba * (1 - kb), (.4 + .3 * ba * (1 - kb)) * a); } }
  // taht (solda) + boş tahtta dik ışık yarığı (yalnız karanlıkta)
  R.kat(2, .9, .6); const S = 400, oy = 880 - .3 * S * KISI.yt('boyK', JUST.yas) + 10; BIZANS.taht(R, J_TX, 880, .62, oy, 1);
  // imparator: tahtta oturur; `kalkıp`ta kalkar ve sağa yürür
  R.kat(3, 1, .7 * (1 - son)); { const u = clamp((lt - K - .25) / (E_(st, 'yerine') - st.at - K + .2)), w = G_yuru(J_TX + 40, 1180, u, S);
    if (ka < .5) D_just(R, { x: J_TX, y: 868 - 30 * ka, boy: S, f: 1, poz: 'otur', basEgim: .05 });
    else D_just(R, { x: w.x, y: 880, boy: S, f: 1, poz: w.poz, faz: w.faz, go: w.go, basEgim: .06 }); }
  if (son > .01) R.sis(.93 * son, '66,61,60');   /* figür bütün olarak söner: siluet, iç çizgi ve kesim payı birlikte koridorun tonuna çekilir (~0,1 görünürlük); baş ayrı değil */
  // karanlık: kandil sönünce bütün koridor (figür dahil) karanlığa gömülür
  R.kat(5, 1, 0); J_dol(R, P.rect(-400, -300, 2700, 1700), 'rgb(8,6,8)', 0, .3 * oda);   /* oda yalnız yarım ton kararır (en çok ~1,2 sn); kandil ve duvar görünür */
  { const u = clamp((lt - K - .25) / (E_(st, 'yerine') - st.at - K + .2)), fx = G_yuru(J_TX + 40, 1180, u, S).x, g = R.g(); if (son > .01) { R.ton(P.rect(0, 0, 1, 1), .5, 0); g.save(); const gr = g.createRadialGradient(fx, 640, 60, fx, 640, 620); gr.addColorStop(0, `rgba(10,8,10,${(.28 * son).toFixed(3)})`); gr.addColorStop(1, 'rgba(10,8,10,0)'); g.fillStyle = gr; g.fillRect(fx - 640, 0, 1280, 1300); g.restore(); } }   /* figürün çevresinde duvar ışığı geniş, yumuşak düşer (ayrı şekil yok) */
  R.kat(6, .9, 0); if (son > .02) { J_dol(R, P.rect(J_TX - 90, oy - 250, 130, 380), 'rgba(214,190,150,1)', 24, .22 * son);   /* boş taht soluk ışıkta (ışık sütunu yok) */ }
  J_kayit(R, t, 1, { tohum: 15 });
}, { kalkip: [340, 520, 300, 380], basi: [1360, 440, 140, 140], kaybolmus: [650, 400, 340, 520], yerine: [940, 420, 300, 480] },
  [[0, { x: 860, y: 560, z: 1.04 }], [1, { x: 1060, y: 560, z: 1.06 }, E.lin]]);

// ═══ P126 (523,11; 6,34 sn) ayrıntı → yakın (P126 + P127): kayıt sürer. Kalem ucu satır sonunda; `görmediğini`de kalkar, geri çekilir (sağ), satır parlaklığını yitirir;
// kamera sayfaya geri çekilir: sayfada küçük bir resim olarak P023'ün sahnesi (figürsüz); `yılları`nda kalem resmin yanında yeni satıra başlar (sağ sütun);
// `suçlamalarla`da sahne resminin üstüne koyu mürekkep lekesi yayılır (karalama; beden ya da imge yok). Plan sonunda kayıt kalkar ═══
pf('P126', (R, st) => { const t = st.t, lt = t - st.at, go = ey(st, 'gormedigini', .45, E.out2), yi = clamp((t - E_(st, 'yillari')) / 1.1), su = ey(st, 'suclamalarla', .7, E.out2), kalk = E.io2(clamp((lt - 5.85) / .45));
  R.palet('krem'); R.havuz(960, 480, 1400, { kar: .3, isi: .12, renk: '255,226,180' });
  R.kat(0, 1, 0); SAYFA.zemin(R, -200, -200, 2320, 1480, 1, { v: .84, tohum: 43 });
  R.kat(1, 1, .2); for (let i = 0; i < 2; i++) SAYFA.satir(R, 320, 180 + i * 76, 1000 - i * 180, 1, i === 0 ? lerp(.14, .36, go) : .3);
  for (let i = 0; i < 6; i++) SAYFA.satir(R, 1260, 420 + i * 70, 330 - (i * 53 % 110), 1, .3);
  R.kat(2, 1, .6); J_sahneMini(R, t, 320, 330, 860);
  R.kat(3, 1, .3); SAYFA.satir(R, 1260, 350, 340 * yi, 1, .1); J_leke(R, 750, 600, 300, su, 7);
  R.kat(4, 1, .9); { let ux, uy; if (yi > 0) { ux = 1260 + 340 * yi; uy = 346; } else { ux = lerp(1320, 1620, go); uy = lerp(176, 120, go); } J_kalem(R, ux, uy, { L: 420, a: -.9 }); }
  J_kayit(R, t, 1 - kalk, { tohum: 16 });
}, { gormedigini: [1250, 90, 300, 140], yillari: [1240, 300, 260, 90], suclamalarla: [600, 480, 300, 240] },
  [[0, { x: 1300, y: 200, z: 2.3 }], ['@gormedigini+0.5', { x: 1330, y: 190, z: 2.2 }, E.lin], [.36, { x: 960, y: 540, z: 1.0 }, E.io2], [1, { x: 960, y: 540, z: 1.04 }, E.lin]]);

// ═══ P128 (529,45; 3,67 sn) orta: kayıt kalkar. Kodeks bugünkü bir çalışma masasında açık (KODEKS-MASA bugün kipi): not fişleri (okunmaz modern yazı), kısa gövdeli masa lambası (kol yok).
// `tarihçi`de lamba yanar (sol üst); `abartılı`da kodeksin koyu sayfası lambanın ışığında solar (orta); `taşlama`da not fişindeki bir satırın altı çizilir (sağ). Kamera yavaş geri çekilir ═══
pf('P128', (R, st) => { const t = st.t, ta = ey(st, 'tarihci', .3, E.out2), ab = ey(st, 'abartili', .6, E.out2), tl = ey(st, 'taslama', .45, E.out2), P = J_P;
  R.havuz(lerp(900, 560, ta), lerp(500, 360, ta), lerp(900, 1500, ta), { kar: lerp(.66, .36, ta), isi: .1, renk: '255,236,200' });
  J_masa(R, .42, { p: .9 });
  // lamba (sol üst): ağır taban, kısa gövde, geniş yatay abajur (kol, askı yok)
  R.kat(2, 1, .7); R.ton(P.ell(400, 470, 110, 22), .2, 1, { kw: 2 }); R.ton(P.rect(388, 330, 24, 140), .24, 1, { kw: 2 });
  R.ton(P.poly([[250, 340], [550, 340], [500, 250], [300, 250]]), lerp(.22, .5, ta), 1, { kw: 3 }); if (ta > 0) { R.dolgu(P.poly([[256, 342], [544, 342], [700, 760], [100, 760]]), `rgba(255,240,206,${(.18 * ta).toFixed(3)})`); R.isik(400, 360, 360, .5 * ta); }
  // kodeks açık (ortada): sol koyu sayfa (lekeli), sağ sayfa; `abartılı`da koyu sayfa ışıkta solar
  R.kat(3, 1, .8); const cx = 960, cy = 620; R.ton(P.poly([[cx - 400, cy - 250], [cx + 400, cy - 250], [cx + 416, cy + 260], [cx - 416, cy + 260]]), .14, 1, { kw: 3 });
  R.ton(P.sp([[cx - 390, cy - 236], [cx - 200, cy - 250], [cx - 4, cy - 230], [cx - 4, cy + 244], [cx - 200, cy + 230], [cx - 392, cy + 244]], true, .3), lerp(.28, .62, ab), 1, { kw: 2 });
  R.ton(P.sp([[cx + 4, cy - 230], [cx + 200, cy - 250], [cx + 390, cy - 236], [cx + 392, cy + 244], [cx + 200, cy + 230], [cx + 4, cy + 244]], true, .3), .66, 1, { kw: 2 });   /* sağ sayfa sabit (solan yalnız sol koyu sayfa) */
  { const r = rng(4); for (let i = 0; i < 6; i++) R.ton(P.ell(cx - 340 + r() * 300, cy - 180 + r() * 380, 14 + r() * 26, 10 + r() * 16, r()), lerp(.16, .46, ab), .7, { kenar: false }); }
  for (let i = 0; i < 9; i++) SAYFA.satir(R, cx - 360, cy - 170 + i * 44, 300, 1, lerp(.12, .3, ab));
  J_sahneMini(R, t, cx + 40, cy - 200, 320); J_leke(R, cx + 200, cy - 100, 112, 1, 7);   /* P126'nın lekeli sahnesi (süreklilik) */
  for (let i = 0; i < 4; i++) SAYFA.satir(R, cx + 40, cy + 40 + i * 44, 170 - i * 20, 1, .26);
  J_kenarNot(R, cx + 236, cy + 30, ey(st, 'taslama', .3, E.out3), 9);   /* `taşlama`: kenar notları düşer */
  // not fişleri (sağ): modern okunmaz yazı (düz ince satırlar); `taşlama`da bir satırın altı çizilir
  R.kat(4, 1, .7); for (const [i, [x, y, a]] of [[1440, 420, -.06], [1500, 640, .05]].entries()) { const c = Math.cos(a), s = Math.sin(a), Q = (u, v) => [x + u * c - v * s, y + u * s + v * c];
    R.ton(P.poly([Q(0, 0), Q(330, 0), Q(330, 200), Q(0, 200)]), .88, 1, { kw: 2 }); for (let k = 0; k < 6; k++) R.cizgi(P.poly([Q(24, 36 + k * 28), Q(300 - (k * 37 % 80), 36 + k * 28)], false), 2, .45, .7);
  }
}, { tarihci: [250, 240, 300, 120], abartili: [560, 380, 400, 480], taslama: [1190, 600, 200, 200] },
  [[0, { x: 960, y: 520, z: 1.12 }], [1, { x: 960, y: 540, z: 1.02 }, E.lin]]);
