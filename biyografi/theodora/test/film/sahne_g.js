// sahne_g.js: G. Konsey (P076-P090, film 307,29-377,32 sn). pf() API (ortak.js); süre, ölçek ve çapalar zaman/film.js'ten.
// Bütün üst düzey adlar G_ önekli. D_ yardımcıları (sahne_d.js: D_ust, D_just, D_kisi, D_kapi, D_mix, D_okre), E_belisarius ve E_flama (sahne_e.js), F_kume ve F_yen (sahne_f.js) doğrudan çağrılır.
// Sabitler (cekim.md): 1 tempo, 2 VURGU (mor yalnız Theodora; Jüstinyen'in chlamys'i nötr koyu), 3 kit (yüz yok, el yok; oturan erkek yalnız tahtta), 5 kayıt katmanı, 7 hassasiyet, 10 BİZANS oda (P003'ün dünyası).
// Merkez notları (bağlayıcı): kullanıcının okuması: cesaret romantize edilmez. Theodora'ya aşağıdan çekim yok (kamera hep göz hizasında), zafer jesti yok (kol yok, adım yalnız P077'deki kafiye),
// ışık onu kahramanlaştırmaz (parıltı küçük, kenar ışığı ince; konuşma planlarında oda ışığı ılık ve düz). Sözler Prokopios'un aktarımı: P080-P088 Savaşlar sayfasının
// temiz kenarı içinde (G_kayit: krem kenar, cilt oluğu, sağ kenarda silik satırlar); P079'da Prokopios'un kalemi ve tahtası görünür; P088'in sonunda kayıt kalkar.
// P086 `kefendir`: ters durak (rüzgâr fazı durur, oda bir kademe kararır, ışık soğur); toz zerresi ve kameranın çok yavaş itmesi sürer (donuk değil). Mor tam değerde.
// P089-P090 (Malalas): kese tek, okre, mor değil; el yok (kollar yen ağzında biter).
'use strict';
const G_P = YOL;
const G_OKRE = 'rgb(172,136,76)';
const G_ust = (R, P, css, a = 1) => D_ust(R, P, css, a);
const G_rgb = (a, b, u) => a.map((x, i) => Math.round(lerp(x, b[i], clamp(u)))).join(',');

// ── kayıt katmanı [K: Savaşlar]: Prokopios'un sayfası. Ekrana sabit (p 0) krem kenar; sol kenarda cilt oluğu, sağ kenarda silik satırlar (yazı değil, el yazısı izi). a: görünürlük ──
function G_kayit(R, a = 1, o = {}) {
  if (a <= .01) return; R.kat(8, 0, .5 * a);
  const L = 56, T = 30, B = 30, Rr = 150, x1 = 1920 - Rr, y1 = 1080 - B, d = (1 - a) * 60;
  const P = G_P.P(q => { q.rect(-40, -40, 2000, 1160); q.moveTo(L - d, T - d); q.lineTo(L - d, y1 + d); q.lineTo(x1 + d * 2, y1 + d); q.lineTo(x1 + d * 2, T - d); q.closePath(); });
  R.ton(P, .9, 1, { kw: 4 });
  R.dolgu(G_P.rect(-40, -40, L + 40 - d, 1160), g => { const gr = g.createLinearGradient(-40, 0, L - d, 0); gr.addColorStop(0, 'rgba(70,52,32,.5)'); gr.addColorStop(1, 'rgba(70,52,32,0)'); return gr; });
  const r = rng(44); for (let i = 0; i < 11; i++) { const y = 118 + i * 62, w = 70 + r() * 46, pts = []; for (let xx = 0; xx < w; xx += 7) pts.push([x1 + d * 2 + 30 + xx, y + Math.sin(xx * .11 + i * 2) * 4 + (r() - .5) * 2]); R.cizgi(G_P.sp(pts, false, .6), 2.2, .42, .6); }
}

// ── pencere (P003'ün penceresi; eklenti.js pencere() kopyası + seçenekler): o.vela 0 açık .. 1 kapalı (iç perde sağdan kapanır), o.gev [3] yelken gevşekliği, o.gIsik gemiler ve su ışık alır ──
function G_pencere(R, t, x0, y0, x1, y1, o = {}) { const w = x1 - x0, h = y1 - y0, kl = G_P.P(q => { q.moveTo(x0, y1); q.lineTo(x0, y0 + w / 2); q.arc(x0 + w / 2, y0 + w / 2, w / 2, Math.PI, 0); q.lineTo(x1, y1); q.closePath(); });
  R.kat(o.kat ?? 1, o.p ?? .6, 0); R.klipYol(kl);
  R.tonGrad(G_P.rect(x0 - 50, y0 - 50, w + 100, h + 100), .5, .72, y0, y1);
  const zy = y0 + h * .62;
  for (const [a, b, hh, tt] of [[x0 + w * .02, x0 + w * .3, h * .2, 4], [x0 + w * .6, x0 + w * .85, h * .15, 5]]) yanginY(R, a, b, zy - h * .04, hh, t, tt, o.atesA ?? .32, true);
  { const r = rng(3); R.ton(G_P.P(q => { q.moveTo(x0 - 60, zy + h * .08); let x = x0 - 60; while (x < x1 + 60) { const bw = w * (.08 + r() * .12), bh = h * (.05 + r() * .12); q.lineTo(x, zy - bh); if (r() < .5) q.lineTo(x + bw * .5, zy - bh - bw * .12); q.lineTo(x + bw, zy - bh); x += bw; } q.lineTo(x1 + 60, zy + h * .08); q.closePath(); }), .36, 1, { kw: 2 }); }
  const gI = o.gIsik || 0; R.tonGrad(G_P.rect(x0 - 50, zy + h * .06, w + 100, h), .56 + .08 * gI, .68, zy, y1);
  if (gI > 0) { for (let i = 0; i < 9; i++) okre(R, G_P.ell(x0 + w * (.15 + i * .09) + Math.sin(t * 2 + i) * 6, zy + h * (.24 + (i % 3) * .05), w * .05, 3), gI); R.isik(x0 + w * .5, zy, w * .7, .6 * gI); }
  if (o.gemi !== false) for (const [i, gx, gs] of [[0, x0 + w * .22, .15], [1, x0 + w * .5, .24], [2, x0 + w * .77, .16]]) G_gemi(R, gx + (o.gemiDx || 0) * w, zy + h * (i === 1 ? .24 : .2), w * gs * .5 * (o.gemiS ?? 1), t, { pay: 2, f: -1, v: lerp(.6, .86, gI), yelken: o.gev ? o.gev[i] : 1, suV: .6 + .12 * gI });
  if (o.duman) BIZ.duman(R, x0 + w * (o.dumanX ?? .85), zy, .35, t, 7);
  R.klipBitir(); R.cizgi(kl, o.pervaz ?? 16, .3, 1);
  const v = o.vela || 0; if (v > .005) { const yon = o.velaYon ?? 1, ru = o.velaRuz ?? 1, kenX = yon > 0 ? x1 + 40 : x0 - 40, xl = yon > 0 ? x1 + 30 - (w + 60) * v : x0 - 30 + (w + 60) * v, sw = Math.sin(t * .9) * 8 * ru, pts = [[kenX, y0 - 20], [xl + sw * .3, y0 - 20]];
    for (let i = 1; i <= 8; i++) pts.push([xl + Math.sin(i * 1.7 + t * .8) * 10 * ru + (i % 2) * 8 * yon, y0 - 20 + i * (h + 40) / 8]); pts.push([kenX, y1 + 20]);
    R.kat((o.kat ?? 1) + 1, o.p ?? .6, .4); R.klipYol(kl); R.ton(G_P.sp(pts, true, .5), o.velaV ?? .44, 1, { kw: 3 });   /* vela: ayrı katman (gemi kâğıdının üstünde) */
    for (let k = 1; k < 4; k++) { const xx = lerp(xl, kenX, k / 4); R.cizgi(G_P.sp([[xx, y0 - 10], [xx + sw * .5 + 6, y0 + h * .5], [xx + sw * .2, y1 + 10]], false, .8), 3, (o.velaV ?? .44) - .1, .6); } R.klipBitir(); }
}


// ── gemi (G v2; Neon/Fable: GEMİ kitinin dik direk + çıplak eğik seren + asılı gövdesi terazi okunuyordu). Pruva yüksek ve sivri, kıç alçak ve yuvarlak (asimetrik);
// gövde altında su çizgisi; seren direğin tepesinden pruvaya uzun, kıça kısa (ortada simetrik değil); yelken serende SARILI kütle (o.yelken > 0: üçgen latin yelken açılır, şişer);
// iki halat (pruva ve kıç ayağı: direkle üçgen kurar, haç değil). o.f pruva yönü, o.iskele 0..1 iskele tahtası iner (P085). Döner: iskele ucu
function G_gemi(R, x, y, s, t, o = {}) { const f = o.f ?? 1, k = s / 100, X = v => x + v * k * f, Y = v => y + v * k, sal = Math.sin(t * 1.1 + x * .01) * 2.5 * k, yl = clamp(o.yelken || 0);
  if (o.su !== false) { R.ton(G_P.sp([[X(-330), Y(18)], [X(380), Y(16)], [X(390), Y(34)], [X(-340), Y(36)]], true, .5), o.suV ?? .72, .9, { kenar: false });
    for (let i = 0; i < 3; i++) R.cizgi(G_P.poly([[X(-300 + i * 230 + Math.sin(t + i) * 10), Y(44 + i * 6)], [X(-210 + i * 230 + Math.sin(t + i) * 10), Y(44 + i * 6)]], false), Math.max(1.4, 3 * k), o.suV != null ? o.suV - .1 : .62, .8); }
  const govde = G_P.sp([[X(-262), Y(-92 + sal)], [X(-236), Y(-40)], [X(-170), Y(30)], [X(120), Y(42)], [X(250), Y(-10)], [X(330), Y(-150 + sal)], [X(352), Y(-178 + sal)], [X(322), Y(-168 + sal)], [X(268), Y(-66 + sal)], [X(-190), Y(-58 + sal)], [X(-236), Y(-70 + sal)]], true, .5);   /* pruva yüksek kıvrık, kıç alçak; derin gövde */
  const mx = X(-20), mt = Y(-430 + sal), direk = G_P.poly([[mx - 6 * k, Y(-50)], [mx + 6 * k, Y(-50)], [mx + 4 * k, mt], [mx - 4 * k, mt]]);
  const s0 = [X(-110), Y(-390 + sal)], s1 = [X(320), Y(-610 + (o.serenDy || 0) + sal)]   /* serenDy: yan yana gemilerde seren açısı farkı (I–L v2 Neon: paralel serenler ray okunuyordu) */, kal = 7 * k, dx = s1[0] - s0[0], dy = s1[1] - s0[1], L = Math.hypot(dx, dy), nx = -dy / L * kal, ny = dx / L * kal;
  const seren = G_P.poly([[s0[0] + nx, s0[1] + ny], [s1[0] + nx, s1[1] + ny], [s1[0] - nx, s1[1] - ny], [s0[0] - nx, s0[1] - ny]]);
  R.cizgi(G_P.poly([[mx, mt], [X(336), Y(-160 + sal)]], false), Math.max(1.2, 2.4 * k), .2, .9); if (yl > .3) R.cizgi(G_P.poly([[X(320), Y(-604 + sal)], [X(250), Y(-30 + sal)]], false), Math.max(1, 1.8 * k), .2, .8 * clamp((yl - .3) / .3));   /* ikinci halat yalnız yelken açıkken (sarılıyken seren-halat-direk üçgeni halka okunuyordu) */   // iki halat, ikisi de pruva tarafında (kıçta halat yok: simetri bozulur)
  let yelkenYol = null; if (yl > .02) { const ym = [lerp(s0[0], s1[0], .45), lerp(s0[1], s1[1], .45) + 20 * k], sk0 = [X(lerp(60, 150, yl)), Y(-78 + sal)], sy = E.out2(yl), sk = [lerp(ym[0], sk0[0], sy), lerp(ym[1], sk0[1], sy)], b = 60 * yl;   /* v4: yelken inerken köşesi serene çekilir, dolu kalır; boş kontur yok */ yelkenYol = G_P.sp([s0, [lerp(s0[0], s1[0], .5) + f * b * k * .3, lerp(s0[1], s1[1], .5) + b * k], s1, [lerp(s1[0], sk[0], .5) + f * b * k * .8, lerp(s1[1], sk[1], .5)], sk, [lerp(sk[0], s0[0], .5), lerp(sk[1], s0[1], .5) + b * k * .2]], true, .6); }
  R.koyu({ l: [govde, direk, seren] }, { pay: o.pay ?? 3, payA: .4 });
  if (yelkenYol) { G_ust(R, yelkenYol, o.yelkenRenk || 'rgb(206,192,162)'); const e = R.IC_RENK; R.IC_RENK = 'rgba(34,24,14,.85)'; R.ic(yelkenYol, Math.max(1.2, 2.6 * k)); R.IC_RENK = e; }   /* v3: dolu üçgen latin yelken, kâğıttan açık, koyu kenarlı (üst tuval): küçük boyda da yelkenli okunur */
  { const ux = dx / L, uy = dy / L, px = -uy, py = ux, up = [], dn = []; for (let i = 0; i <= 12; i++) { const u = .04 + i / 12 * .9, r = (6 + 20 * Math.sin(u * Math.PI) * (1 - .25 * u)) * k * (1 - yl * .75), cx = s0[0] + dx * u, cy = s0[1] + dy * u; up.push([cx - px * r * .5, cy - py * r * .5]); dn.push([cx + px * r * 1.3, cy + py * r * 1.3]); }   /* sarılı yelken: tek iğ biçimli kumaş kütlesi serenin altında (boncuk dizisi değil) */
    { const rul = G_P.sp([...up, ...dn.reverse()], true, .6); G_ust(R, rul, o.rulo || 'rgb(168,150,118)'); const e = R.IC_RENK; R.IC_RENK = 'rgba(34,24,14,.85)'; R.ic(rul, Math.max(1, 2 * k)); R.IC_RENK = e; }   /* v4: sarılı rulo dolu ve opak (açık kâğıtta içi boş badem okunuyordu) */ for (const u of [.3, .55, .78]) { const cx = s0[0] + dx * u, cy = s0[1] + dy * u, r = (6 + 20 * Math.sin(u * Math.PI)) * k * (1 - yl * .75); R.ic(G_P.poly([[cx - px * r * .5, cy - py * r * .5], [cx + px * r * 1.3 + ux * 3 * k, cy + py * r * 1.3 + uy * 3 * k]], false), Math.max(1, 1.6 * k)); } }
  if (o.iskele != null) { const ix = X(o.iskeleX ?? 120), iy = Y(-40), a = lerp(1.15, -.16, o.iskele), Li = (o.iskeleL ?? 320) * k, ex = ix + Math.cos(a) * Li * f, ey = iy - Math.sin(a) * Li; R.ton(G_P.poly([[ix, iy - 8 * k], [ex, ey - 8 * k], [ex, ey + 8 * k], [ix, iy + 8 * k]]), .32, 1, { kw: 3 }); return [ex, ey]; }
  return null; }
// ── konsey odası (P003'ün seti, tek dünya): oda zy 900, pencere 1060-1440 × 230-780, sütunlar 1000 ve 1500, vela 1560-1900, taht 560 ──
const G_K = { jx: 560, JS: 420, zy: 900 };
function G_oda(R, t, o = {}) {
  R.kat(0, .6, 0); BIZANS.oda(R, t, { zy: 900, tohum: 9 });
  G_pencere(R, t, 1060, 230, 1440, 780, { kat: 1, p: .6, duman: true, dumanX: .12, ...(o.pen || {}) });
  R.kat(2, .85, .5); BIZANS.sutun(R, 1000, 905, 190, 110); BIZANS.sutun(R, 1500, 905, 190, 110); BIZANS.perde(R, 1560, 1900, 200, 900, t, { bag: 1620, v: .66 });
  const oy = 870 - .3 * G_K.JS * KISI.yt('boyK', JUST.yas) + 10; BIZANS.taht(R, G_K.jx, 900, .75, oy, 1);
}
// alçak sehpa (masa yok; T3 düzeni): kapalı sandık + mum + katlı harita. o.mumYat: alev yatışı (radyan), o.sandikIsik
function G_sehpa(R, t, o = {}) { R.kat(4, 1, .8);
  R.ton(G_P.rect(820, 930, 300, 18), .4, 1, { kw: 3 }); R.ton(G_P.rect(840, 948, 14, 70), .34, 1, { kenar: false }); R.ton(G_P.rect(1086, 948, 14, 70), .34, 1, { kenar: false });
  R.ton(G_P.rect(846, 876, 104, 54), lerp(.3, .46, o.sandikIsik || 0), 1, { kw: 3 }); R.ton(G_P.rect(842, 868, 112, 12), lerp(.36, .54, o.sandikIsik || 0), 1, { kw: 2 });   // kapalı sandık (yalnız yatay bant; dik kayış yok)
  R.ton(G_P.poly([[1000, 930], [1104, 930], [1096, 914], [1008, 914]]), .62, 1, { kw: 3 });   // katlı harita
  R.ton(G_P.rect(964, 872, 20, 58), .84, 1, { kw: 2 });   // mum
  const fl = Math.sin(t * 11) * .08, a = (o.mumYat || 0) + fl, cx = 974, cy = 870, L2 = 36 + Math.sin(t * 7) * 2.5;
  if (o.mumIsik != null) { const g = R.g(), gr = g.createRadialGradient(cx, cy - 14, 0, cx, cy - 14, 70); gr.addColorStop(0, `rgba(255,214,150,${(.55 * o.mumIsik).toFixed(3)})`); gr.addColorStop(1, 'rgba(255,214,150,0)'); g.save(); g.fillStyle = gr; g.fillRect(cx - 70, cy - 84, 140, 140); g.restore(); }   // mumun yakın ışığı (sehpada)
  R.ates(G_P.sp([[cx - 7, cy], [cx - 4 + Math.sin(a) * L2 * .5, cy - Math.cos(a) * L2 * .55], [cx + Math.sin(a) * L2, cy - Math.cos(a) * L2], [cx + 5 + Math.sin(a) * L2 * .45, cy - Math.cos(a) * L2 * .5], [cx + 7, cy]], true, .9), .7, { a: .9 });
}
// Theodora (imparatoriçe): mor tam değer, yaka + diadem (eklenti.js theo)
const G_theo = (R, o) => theo(R, { ruzgar: .14 * Math.sin((o.t || 0) * .9), ...o }, o.v ?? 1, true);
// danışman (mor yok; başı açık, 532 erkek)
const G_dan = (R, o) => R.kisi({ ...DAN, basEgim: .05, golge: false, ...o });
// yürüyen kişi: a → b, u 0..1; faz adım uzunluğundan (ayak kaymasın: adım ≈ 0,8 boy)
const G_yuru = (a, b, u, boy) => ({ x: lerp(a, b, u), poz: u > 0 && u < 1 ? 'yuru' : 'dur', faz: Math.abs(b - a) * u / (boy * .8), go: Math.min(1, Math.sin(u * Math.PI) * 2.2) });

// ── kesit (P076, P079): DÜZ-KÂĞIT üstünde yırtık kenarlı yapı kesiti. Solda konsey odası, ortada kapalı geçit (tek kanatlı kapı oda ucunda), sağ üstte loca, sağ altta tribün ve kalabalık.
// Sağ kenar payı (x > 1700) düz kâğıt: P079'da kâtip orada (olay mekânının dışında). o.top toplanma, o.sik sıklaşma, o.gec geçit ışığı, o.kapi kapı açıklığı
const G_KS = { ox0: 130, ox1: 780, oy0: 240, oy1: 870, gx1: 1180, gy0: 690, ly0: 400, ly1: 640, lx1: 1590, tx0: 1250, ty0: 680, kenar: 1690 };
const G_KDAN = [[330, 540], [410, 600], [690, 650], [745, 700]];   // danışmanlar: dağınık → pencerenin önünde küme
function G_kesit(R, t, o = {}) { const K = G_KS;
  R.kat(0, .9, 0); R.ton(G_P.rect(-800, -600, 3600, 2400), .82, 1, { kenar: false });
  for (let i = 0; i < 5; i++) R.cizgi(G_P.poly([[-800, 980 + i * 22], [2800, 980 + i * 22]], false), 1.4, .74, .35);   // kâğıt lifi
  // yapı kütlesi (kesit poşesi): yırtık dış kenar, içi eğik paralel tarama (kesişme yok)
  R.kat(1, .95, .5); const r = rng(17), dis = []; const kos = [[96, 176], [1680, 200], [1700, 948], [80, 936]];
  for (let s = 0; s < 4; s++) { const [a, b] = kos[s], [c, d] = kos[(s + 1) % 4]; for (let i = 0; i < 14; i++) { const u = i / 14; dis.push([lerp(a, c, u) + (r() - .5) * 14, lerp(b, d, u) + (r() - .5) * 14]); } }
  const kut = G_P.poly(dis); R.ton(kut, .3, 1, { kw: 5 });
  R.klipYol(kut); for (let i = -20; i < 40; i++) R.cizgi(G_P.poly([[i * 60, 120], [i * 60 + 900, 1000]], false), 2, .24, .5); R.klipBitir();
  // odalar (kesitte açılan boşluklar)
  const oda = G_P.rect(K.ox0, K.oy0, K.ox1 - K.ox0, K.oy1 - K.oy0), gec = G_P.rect(K.ox1 - 4, K.gy0, K.gx1 - K.ox1 + 8, K.oy1 - K.gy0),
    loca = G_P.rect(K.gx1 - 4, K.ly0, K.lx1 - K.gx1 + 4, K.ly1 - K.ly0), trib = G_P.poly([[K.tx0, K.ty0], [K.kenar - 10, K.ty0], [K.kenar - 10, K.oy1], [K.gx1 + 4, K.oy1], [K.gx1 + 4, K.ly1 + 70]]);
  R.ton(oda, .6, 1, { kw: 4 }); R.ton(loca, .58, 1, { kw: 4 }); R.ton(trib, .66, 1, { kw: 4 });
  R.ton(gec, lerp(.16, .7, o.gec || 0), 1, { kw: 4 });
  // geçit → loca merdiveni (basamaklar, sağ uçta)
  for (let i = 0; i < 4; i++) R.ton(G_P.rect(K.gx1 - 40 - i * 0, K.oy1 - 30 - i * 30, 40 + i * 0, 30 + i * 30), .4, 1, { kw: 2 });
  // konsey odası (minyatür): friz, kemerli pencere (gün ışığı), taht, oturan Jüstinyen
  R.kat(2, 1, .5); R.klipYol(oda);
  R.ton(G_P.rect(K.ox0, K.oy0, K.ox1 - K.ox0, 46), .5, 1, { kenar: false }); for (let i = 0; i < 12; i++) R.cizgi(G_P.poly([[K.ox0 + i * 56 + 6, K.oy0 + 23], [K.ox0 + i * 56 + 28, K.oy0 + 8], [K.ox0 + i * 56 + 50, K.oy0 + 23], [K.ox0 + i * 56 + 28, K.oy0 + 38]]), 1.6, .36, .5);
  const wx = 520, ww = 190, wy0 = 330, wy1 = 640; R.ton(G_P.P(q => { q.moveTo(wx, wy1); q.lineTo(wx, wy0 + ww / 2); q.arc(wx + ww / 2, wy0 + ww / 2, ww / 2, Math.PI, 0); q.lineTo(wx + ww, wy1); q.closePath(); }), .8, 1, { kw: 3 });
  R.ton(G_P.rect(wx, wy0 + 180, ww, 130), .7, 1, { kenar: false }); for (let i = 0; i < 3; i++) R.cizgi(G_P.poly([[wx + 20 + i * 50, wy0 + 205 + i * 22], [wx + 60 + i * 50, wy0 + 205 + i * 22]], false), 2, .55, .7);
  R.ton(G_P.rect(K.ox0, K.oy1 - 12, K.ox1 - K.ox0, 12), .44, 1, { kenar: false });
  { const JS = 230, oy = 866 - .3 * JS * KISI.yt('boyK', JUST.yas) + 6; BIZANS.taht(R, 230, 870, .41, oy, 1); D_just(R, { x: 230, y: 852, boy: JS, f: 1, poz: 'otur' }); }
  const tp = o.top || 0; for (const [i, [a, b]] of G_KDAN.entries()) { const boy = 236 - (i % 2) * 12, w = G_yuru(a, b, clamp(tp * 1.15 - i * .05), boy); G_dan(R, { yas: .6 + (i % 3) * .1, ...w, y: 870, boy, f: b > a ? 1 : -1 }); }
  R.klipBitir();
  // kapalı geçit: tek kanatlı kapı oda ucunda (orta dikiş yok)
  R.kat(2, 1, .5); R.klipYol(gec); D_kapi(R, K.ox1 + 22, K.oy1, 86, 150, o.kapi ?? 1, .44, .14); R.klipBitir();
  // loca: boş, alçak düz tepeli koltuk + dolu taş parapet
  R.klipYol(loca); R.ton(G_P.rect(K.gx1, K.ly0, K.lx1 - K.gx1, 40), .5, 1, { kenar: false }); R.ton(G_P.rect(1330, 540, 90, 100), .44, 1, { kw: 2 }); R.ton(G_P.rect(1320, 532, 110, 14), .5, 1, { kw: 2 }); R.klipBitir();
  R.ton(G_P.rect(K.lx1 - 70, K.ly1 - 80, 80, 86), .4, 1, { kw: 3 });
  // tribün: kademeli basamaklar + kalabalık şeritleri (baştan sallanır; `Locayla`da yeni sıralar alttan katılır: sıklaşma)
  R.kat(3, 1, .5); R.klipYol(trib);
  for (let k = 0; k < 5; k++) R.ton(G_P.rect(K.gx1, K.ty0 + 30 + k * 44, 600, 8), .5, 1, { kenar: false });
  const sk = o.sik || 0;
  for (const [y, s, th] of [[792, 10.5, 81], [884, 13, 83]]) F_kume(R, { y, x0: K.gx1 + 20, x1: K.kenar + 20, s, tohum: th, t, dalga: .7, sopa: .2, salla: 1, burun: .5, dagink: true });
  if (sk > 0) for (const [y, s, th] of [[748, 10, 91], [840, 12, 92]]) F_kume(R, { y: y + (1 - sk) * 70, x0: K.gx1 + 50, x1: K.kenar + 20, s, tohum: th, t, dalga: .7, sopa: .15, salla: 1, renk: `rgba(24,19,15,${clamp(sk * 1.4).toFixed(3)})`, payA: .5 * sk });
  R.klipBitir();
}
// kâtip (Prokopios; yalnız P079): başı açık, uzun cübbe, göğsüne yaslı kapalı yazı tahtası; tüy kalem tahtanın dış kenarına paralel, ucu yukarı, başa uzak, tahtayla kesişmez
function G_katip(R, o) { const f = o.f || 1, a = o.a ?? 1;
  const k = KISI.yap({ cins: 'e', yas: .5, donem: '532', sac: 'kisa', x: o.x, y: o.y, boy: o.boy, f, poz: o.poz, faz: o.faz, go: o.go, kolCik: .35, basEgim: .08 });   /* kollar cübbe altında; öne uzanan kol yok */
  R.koyu(k.koyu, { renk: `rgba(24,19,15,${a.toFixed(3)})`, payA: a }); if (k.ic.l.length && a > .5) R.ic(k.ic, Math.max(1.4, k.boy * .004));
  const S = k.boy, [ox, oy] = k.omuz, cx = ox + f * S * .07, cy = oy + S * .15, tw = S * .12, th = S * .17, rot = -f * .18, c = Math.cos(rot), s = Math.sin(rot), Q = (u, v) => [cx + u * c - v * s, cy + u * s + v * c];
  G_ust(R, G_P.poly([Q(-tw / 2, -th / 2), Q(tw / 2, -th / 2), Q(tw / 2, th / 2), Q(-tw / 2, th / 2)]), 'rgb(150,124,88)', a);   // tahta (açık ahşap)
  G_ust(R, G_P.poly([Q(-tw / 2 + 4, -th / 2 + 4), Q(tw / 2 - 4, -th / 2 + 4), Q(tw / 2 - 4, th / 2 - 4), Q(-tw / 2 + 4, th / 2 - 4)]), 'rgb(176,150,110)', a);
  const kx = tw / 2 + S * .016, q0 = Q(f * kx, th * .45), q1 = Q(f * kx, -th * .78), q2 = Q(f * (kx + S * .03), -th * .5);   // kalem: tahtanın dış kenarına paralel, ucu yukarı (baştan uzak; tepe omzun altında)
  G_ust(R, G_P.sp([q0, [q1[0] - f * 2, q1[1]], q2], true, .7), 'rgb(232,220,194)', a); G_ust(R, G_P.poly([q0, q1, [q1[0] + f * 3, q1[1]], [q0[0] + f * 3, q0[1]]]), 'rgb(60,44,30)', a);
  return k; }

// ═══ P076 (307,29; 6,51 sn) geniş: kesit. `toplanıyor`da odadaki figürler pencerenin önünde kümelenir (sol); `Locayla`da tribün kalabalığına alttan yeni sıralar katılır (sağ); `geçit`te geçit koyudan açığa çıkar (orta) ═══
pf('P076', (R, st) => { const t = st.t, tp = ey(st, 'toplaniyor', 1.0, E.out2), sk = ey(st, 'locayla', .6, E.out2), gc = ey(st, 'gecit', .5, E.out2);
  R.havuz(900, 520, 1300, { kar: .28, isi: .06, renk: '255,228,190', kat: 7 });
  G_kesit(R, t, { top: tp, sik: sk, gec: gc, kapi: 1 });
}, { toplaniyor: [300, 520, 480, 360], locayla: [1260, 700, 420, 200], gecit: [800, 690, 360, 180] },
  [[0, { x: 790, y: 560, z: 1.1 }], [.32, { x: 860, y: 560, z: 1.1 }, E.lin], [.5, { x: 905, y: 558, z: 1.1 }, E.lin], [.78, { x: 975, y: 556, z: 1.1 }, E.lin], [1, { x: 1010, y: 556, z: 1.1 }, E.lin]]);

// ═══ P077 (313,80; 6,57 sn) orta → geniş → orta (P077 + P078): konsey odası, P003'ün seti ve adımı. `bekliyor`da pencerede öndeki geminin yelkeni şişer; `kalalım`da iki danışman tahtın soluna,
// `gidelim`de üçü pencereye yürür; kamera geri çekilir (genişe); `kadın`da Theodora gölgeden pencere ışığına bir adım (P003 kafiyesi); başlar ona döner (kamera itmesinin içinde, `söz` çapası atıldı) ═══
const G_DN = [{ x: 720, s: 290, yas: .62, boy: 440 }, { x: 785, s: 425, yas: .76, boy: 424 }, { x: 850, g: 1000, yas: .66, boy: 446 }, { x: 915, g: 1070, yas: .82, boy: 420 }, { x: 975, g: 1140, yas: .58, boy: 436 }];
pf('P077', (R, st) => { const t = st.t, lt = t - st.at, be = ey(st, 'bekliyor', .5, E.out2), ka = ey(st, 'kalalim', 1.0, E.out2), gi = ey(st, 'gidelim', .9, E.out2), kd = ey(st, 'kadin', .8, E.out2), K = E_(st, 'kadin') - st.at;
  const tx = lerp(1660, 1550, kd), don = lt > K + .45;   /* v2: baş pencere kemerinin dışında, sütunun önünde (hale/niş okunmasın) */
  R.havuz(lerp(1300, 1420, kd), 470, lerp(640, 780, kd), { kar: .6, isi: .14, renk: '255,222,176', kat: 6, parla: { x: tx - 60, y: 600, r: 100, a: .3 * kd } }); R.kenarIsik({ katlar: [3, 5], d: 3, r: 900, a: .2 + .45 * kd, x: 1250, y: 330 });
  G_oda(R, t, { pen: { gev: [1, lerp(.45, 1, be), 1], gIsik: .5 * be } });
  R.kat(3, .85, .7); D_just(R, { x: G_K.jx, y: 870, boy: G_K.JS, f: 1, poz: 'otur', basEgim: .05 });
  for (const [i, d] of G_DN.entries()) { const u = d.s != null ? clamp(ka * 1.1 - i * .08) : clamp(gi * 1.1 - (i - 2) * .07), w = G_yuru(d.x, d.s ?? d.g, u, d.boy);
    G_dan(R, { yas: d.yas, ...w, y: 900, boy: d.boy, f: d.s != null ? (u > 0 && !don ? -1 : (don ? 1 : 1)) : 1 }); }
  G_sehpa(R, t);
  R.kat(5, 1, .9); G_theo(R, { x: tx, y: 905, boy: 640, f: -1, poz: kd > 0 && kd < 1 ? 'yuru' : 'dur', faz: kd * .5, go: Math.sin(kd * Math.PI), t, v: kd });
}, { bekliyor: [1150, 440, 220, 260], kalalim: [240, 420, 520, 500], gidelim: [820, 420, 400, 500], kadin: [1450, 250, 320, 680] },
  [[0, { x: 900, y: 556, z: 1.26 }], ['@gidelim', { x: 925, y: 552, z: 1.3 }, E.lin], ['@kadin-0.55', { x: 1040, y: 540, z: 1.0 }], ['@kadin', { x: 1044, y: 540, z: 1.005 }, E.lin], [1, { x: 1420, y: 500, z: 1.52 }]]);

// ═══ P079 (320,37; 5,12 sn) geniş: kesit. [K: Savaşlar] figür olarak girer: `Prokopios`ta kesitin dışında, sağ kenar payında kâtip ışığa çıkar (tahta + kalem);
// `ihtimalle`de kenar payında bir adım daha dışa; kamera geçidin kapısına iter; `odada`da tek kanatlı kapı kapanır, kâtip dışarıda kalır ═══
pf('P079', (R, st) => { const t = st.t, pr = ey(st, 'prokopios', .5, E.out2), ih = ey(st, 'ihtimalle', .7, E.out2), od = ey(st, 'odada', .45, E.out2);
  R.havuz(lerp(1200, 1500, pr), 560, 1300, { kar: .3, isi: .06, renk: '255,228,190', kat: 7 });
  G_kesit(R, t, { top: 1, sik: 1, gec: 1, kapi: 1 - od });
  // kenar payı: kâtip gölgeden ışığa (düz kâğıtta yumuşak gölge çekilir)
  R.kat(4, 1, .6); { const g = R.g(); R.ton(G_P.rect(0, 0, 1, 1), .5, 0); g.save(); g.globalAlpha = .5 * (1 - pr); g.fillStyle = 'rgb(60,44,28)'; g.filter = 'blur(30px)'; g.fillRect(1700, 380, 300, 640); g.restore(); }
  const w = G_yuru(1790, 1850, ih, 320); G_katip(R, { ...w, y: 900, boy: 320, f: -1, a: lerp(.3, 1, pr) });
}, { prokopios: [1700, 560, 220, 360], ihtimalle: [1740, 560, 200, 360], odada: [800, 710, 110, 160] },
  [[0, { x: 960, y: 560, z: 1.0 }], ['@prokopios-0.3', { x: 1000, y: 570, z: 1.03 }], ['@ihtimalle-0.5', { x: 1060, y: 600, z: 1.1 }], ['@ihtimalle', { x: 1062, y: 601, z: 1.105 }, E.lin], ['@odada-0.5', { x: 1076, y: 610, z: 1.14 }], [1, { x: 1080, y: 612, z: 1.155 }, E.lin]]);

// ═══ P080 (325,49; 4,03 sn) yakın, nesne: mantonun omuzdan inen kıvrımı, geniş yaka (seyrek inci), sağ omuzda okre toka; baş kadraj dışında. [K: Savaşlar] sayfa kenarı.
// `kurtuluş`ta pencereden liman ışığı yakanın taşlarına vurur (üst); `kaçmanın`da manto kıvrımı bir adımla kayar (orta); `değil`de perdenin gölgesi yakanın üstünden geçip mantoya oturur (sağ) ═══
pf('P080', (R, st) => { const t = st.t, ku = ey(st, 'kurtulus', .5, E.out2), ka = ey(st, 'kacmanin', .6, E.out2), de = ey(st, 'degil', .7, E.out2);
  R.havuz(lerp(760, 900, ku), 330, lerp(700, 860, ku), { kar: .55, isi: .12, renk: '255,224,180', kat: 6, parla: { x: 860, y: 300, r: 170, a: .32 * ku } });
  R.kenarIsik({ katlar: [3], d: 3, r: 1000, a: .25 + .35 * ku, x: 420, y: 120 });
  R.kat(0, .4, 0); R.ton(G_P.rect(-800, -600, 3600, 2400), .3, 1, { kenar: false });
  for (let i = 0; i < 3; i++) R.ton(G_P.rect(-200 + i * 760, 80, 700, 900), .38, 1, { kenar: false });   // mermer pano gölgede
  R.kat(1, .6, .3); BIZANS.perde(R, 1380, 2100, -60, 1200, t, { bag: 1500, v: .56 });
  R.kat(3, 1, .9); const k = G_theo(R, { x: 930 + 70 * ka, y: 2170, boy: 2500, f: -1, poz: ka > 0 && ka < 1 ? 'yuru' : 'dur', faz: ka * .5, go: Math.sin(ka * Math.PI) * .7, t, basEgim: .04 });
  { const [ox, oy] = k.omuz, S = k.boy, tx = ox - S * .085, ty = oy + S * .045; R.okre(G_P.ell(tx, ty, S * .017, S * .017)); R.ic(G_P.ell(tx, ty, S * .01, S * .01), 2.4);   // sağ omuz tokası (okre, mor değil)
    // geniş yaka: mantonun üst kenarında seyrek taşlar (VURGU tonunda, okre yuvalı; koyu omuz bandı yok). `kurtuluş`ta liman ışığı taşlara vurur
    for (const u of [.12, .5, .9]) { const x = lerp(ox - S * .05, ox + S * .07, u), y = oy + S * (.014 + .012 * Math.sin(u * Math.PI)), rr = S * .0052;   /* yalnız üç taş, seyrek (boncuk dizisi değil) */
      R.okre(G_P.ell(x, y, rr * 1.5, rr * 1.35)); G_ust(R, G_P.ell(x, y, rr, rr * .9), `rgb(${G_rgb([124, 58, 150], [176, 118, 200], ku * (1 - Math.abs(u - .35)))})`); } }
  // perdenin gölgesi: yumuşak, çapraz bant; yakanın üstünden geçip mantoya oturur
  if (de > 0) { const g = R.g(); R.ton(G_P.rect(0, 0, 1, 1), .5, 0); const x = lerp(1500, 1040, de), y = lerp(300, 640, de); g.save(); g.globalAlpha = .58 * Math.min(1, de * 3); g.fillStyle = 'rgb(20,12,8)'; g.filter = 'blur(22px)';
    g.beginPath(); g.moveTo(x - 160, y - 300); g.lineTo(x + 220, y - 300); g.lineTo(x + 440, y + 520); g.lineTo(x + 40, y + 520); g.closePath(); g.fill(); g.restore(); }
  G_kayit(R, 1);
}, { kurtulus: [700, 160, 420, 260], kacmanin: [700, 420, 560, 520], degil: [1000, 300, 560, 600] },
  [[0, { x: 960, y: 540, z: 1.0 }], ['@kacmanin-0.4', { x: 966, y: 546, z: 1.03 }], ['@degil', { x: 972, y: 550, z: 1.045 }, E.lin], [1, { x: 976, y: 552, z: 1.06 }]]);

// ═══ P081 (329,53; 3,22 sn) orta: Jüstinyen tahtta (oturan erkek tam boy), danışmanlar ayakta, Theodora tahtın önünde ayakta, ona dönük; sehpada mum.
// `insan`da mum alevi yana yatar (alt orta); `ölür`de tahtın solundaki danışmanlardan birinin başı ona döner (sol). [K: Savaşlar] ═══
pf('P081', (R, st) => { const t = st.t, in_ = ey(st, 'insan', .35, E.out2), ol = ey(st, 'olur', .2, E.out2);
  R.havuz(950, 480, 820, { kar: .55, isi: .12, renk: '255,222,176', kat: 6, parla: { x: 880, y: 560, r: 90, a: .2 } }); R.kenarIsik({ katlar: [3, 5], d: 3, r: 900, a: .45, x: 1250, y: 330 });
  G_oda(R, t, { pen: {} });
  R.kat(3, .85, .7); D_just(R, { x: G_K.jx, y: 870, boy: G_K.JS, f: 1, poz: 'otur', basEgim: .06 });
  G_dan(R, { yas: .62, x: 290, y: 900, boy: 440, f: ol > .5 ? 1 : -1 }); G_dan(R, { yas: .76, x: 425, y: 900, boy: 424, f: 1 });
  G_dan(R, { yas: .66, x: 1120, y: 900, boy: 446, f: -1 }); G_dan(R, { yas: .58, x: 1190, y: 900, boy: 436, f: -1 });
  G_sehpa(R, t, { mumYat: -1.25 * in_, mumIsik: 1 - .6 * in_ });
  R.kat(5, 1, .9); G_theo(R, { x: 860, y: 905, boy: 640, f: -1, t, basEgim: .02 });   /* v2: baş duvar panosunun önünde, kemerin dışında */
  G_kayit(R, 1);
}, { insan: [935, 800, 80, 90], olur: [280, 420, 140, 140] },
  [[0, { x: 900, y: 560, z: 1.18 }], ['@insan-0.35', { x: 912, y: 560, z: 1.185 }], ['@olur', { x: 926, y: 560, z: 1.19 }, E.lin], [1, { x: 940, y: 560, z: 1.2 }]]);

// ═══ P082 (332,75; 4,91 sn) ayrıntı: sehpanın yüzeyi; solda yol çantası, sağda katlı mor kumaş (Theodora'nın; Jüstinyen kadrajda yok). [K: Savaşlar]
// `kaçak`ta çanta sehpanın sol kenarından kayıp düşer (sol); `Bu`nda kumaş kendiliğinden açılır, kareyi doldurur, koyudan en parlak hâline çıkar (sağ); `ayrılmayayım`da üst kıvrım iner, kumaş durulur ═══
function G_kumas(R, t, u, dur, o = {}) {   // u açılma 0..1, dur: son kıvrım 0..1. Çapraz kıvrımlar (dikey ya da yatay açık şerit yok)
  const x0 = lerp(1160, -120, E.io2(u)), y0 = lerp(560, -60, E.io2(u)), x1 = lerp(1660, 2080, E.io2(u)), y1 = lerp(820, 1160, E.io2(u)), dal = (1 - dur) * u * 9, P = [];
  P.push([x0, y0 + 40]); for (let i = 0; i <= 6; i++) { const v = i / 6; P.push([lerp(x0, x1, v), y0 + Math.sin(v * 5 + t * 2) * dal + (i === 6 ? lerp(-40, 30, dur) : 0)]); } P.push([x1 + 10, lerp(y0, y1, .5)]); P.push([x1, y1]); P.push([x0, y1]);
  const kol = D_mix([58, 32, 70], D_TAM, u), parl = D_mix([72, 40, 86], [148, 82, 176], u);
  const yol = G_P.sp(P, true, .6); R.koyu(yol, { pay: 4 }); G_ust(R, yol, kol);
  const n = u > .1 ? 6 : 3; for (let i = 0; i < n; i++) { const v = (i + .5) / n, cx = lerp(x0, x1, v), sw = Math.sin(t * 1.6 + i * 1.3) * dal * 1.4;
    G_ust(R, G_P.sp([[cx - (x1 - x0) * .06, y0 + 10], [cx + (x1 - x0) * .02 + sw, lerp(y0, y1, .35)], [cx + (x1 - x0) * .14 + sw * .5, lerp(y0, y1, .7)], [cx + (x1 - x0) * .2, y1], [cx + (x1 - x0) * .12, y1], [cx + (x1 - x0) * .07 + sw * .4, lerp(y0, y1, .65)], [cx - (x1 - x0) * .02 + sw, lerp(y0, y1, .3)], [cx - (x1 - x0) * .1, y0 + 10]], true, .7), parl, .55); }
  if (dur > 0 && dur < 1) { const bx = lerp(260, 2000, dur), A = Math.min(1, dur * 6) * (1 - dur * dur);   /* `ayrılmayayım`: kumaşın üstünden geniş bir ışık geçer, kıvrımlar durulur */
    G_ust(R, G_P.poly([[bx - 160, y0 - 40], [bx + 120, y0 - 40], [bx + 420, y1 + 40], [bx + 140, y1 + 40]]), 'rgb(172,110,200)', .75 * A); }
  if (u < .05) for (let i = 1; i < 3; i++) R.ic(G_P.poly([[x0 + 10, y0 + i * (y1 - y0) / 3], [x1 - 10, y0 + i * (y1 - y0) / 3 + 6]], false), 2.4);   // katlı: kat çizgileri (yatay kısa)
}
pf('P082', (R, st) => { const t = st.t, lt = t - st.at, kc = ey(st, 'kacak', .8, E.lin), bu = ey(st, 'bu', .6, E.out2), ay = ey(st, 'ayrilmayayim', .5, E.out2), lx = 700 + 220 * Math.sin(lt * .35);
  R.havuz(lerp(lx, 1100, bu), 520, lerp(900, 1300, bu), { kar: .5, isi: .12, renk: '255,226,186', kat: 6 });
  R.kat(0, .4, 0); R.ton(G_P.rect(-800, -600, 3600, 2400), .2, 1, { kenar: false });
  R.kat(1, .8, .4); const ust = G_P.poly([[300, 420], [2200, 420], [2200, 1300], [100, 1300]]); R.ton(ust, .46, 1, { kw: 5 });
  R.klipYol(ust); for (let i = 0; i < 9; i++) R.cizgi(G_P.sp([[-100, 470 + i * 78], [700, 462 + i * 80 + Math.sin(i) * 8], [2200, 476 + i * 82]], false, .8), 2, .4, .4);
  { const g = R.g(); g.save(); g.globalAlpha = .28; g.fillStyle = 'rgb(255,232,196)'; g.filter = 'blur(40px)'; g.beginPath(); g.moveTo(lx - 120, 420); g.lineTo(lx + 160, 420); g.lineTo(lx + 420, 1100); g.lineTo(lx + 60, 1100); g.closePath(); g.fill(); g.restore(); } R.klipBitir();   // ışık kayıyor
  R.ton(G_P.poly([[300, 420], [100, 1300], [86, 1300], [288, 420]]), .3, 1, { kenar: false });   // sehpanın sol kenarı
  // yol çantası: kayıp kenardan düşer (düşüşte döner, kadrajdan çıkar)
  R.kat(3, 1, .8); { const sx = lerp(560, 300, E.out2(clamp(kc / .35))), dk = clamp((kc - .3) / .7), x = sx - dk * 120, y = 660 + dk * dk * 700, a = -dk * 1.1;
    const m = new DOMMatrix().translate(x, y).rotate(a * 57.3), T2 = p => yolMat(p, m);
    R.koyu({ l: [T2(G_P.sp([[-200, 40], [-170, -70], [-60, -120], [-20, -150], [30, -150], [60, -118], [170, -80], [210, 30], [150, 120], [-150, 120]], true, .8))] }, { pay: 5 });   // yumuşak deri heybe (bağlı ağız; sap yok)
    G_ust(R, T2(G_P.sp([[-178, -40], [-60, -104], [70, -100], [180, -36], [40, 46], [-40, 46]], true, .7)), 'rgb(70,54,40)');   // kapak (üçgen kapak, okre düğme)
    G_ust(R, T2(G_P.ell(0, 30, 15, 12)), G_OKRE); R.ic(T2(G_P.sp([[-178, -40], [-40, 46], [40, 46], [180, -36]], false, .6)), 2.4); }
  R.kat(4, 1, .8); G_kumas(R, t, bu, ay);
  G_kayit(R, 1);
}, { kacak: [300, 480, 460, 340], bu: [1150, 520, 560, 360], ayrilmayayim: [200, 200, 700, 600] },
  [[0, { x: 960, y: 560, z: 1.0 }], ['@bu-0.4', { x: 990, y: 560, z: 1.06 }], ['@bu', { x: 992, y: 560, z: 1.065 }, E.lin], [1, { x: 1000, y: 560, z: 1.09 }]]);

// ═══ P083 (337,66; 6,11 sn) geniş → orta (P083a + P083b): sağda Theodora ayakta sabit (küçük ölçek; adım yok), solda tahtta Jüstinyen; pencere ışığı aralarında kayıyor.
// `görmeyeyim`de pencerenin velası kapanır, liman görünmez (arka); kamera Jüstinyen'e iter (diz üstü orta); `imparator`da Jüstinyen'in başı kalkıp pencereye döner (üst). [K: Savaşlar] ═══
pf('P083', (R, st) => { const t = st.t, lt = t - st.at, gm = ey(st, 'gormeyeyim', .7, E.out2), ip = ey(st, 'imparator', .35, E.out2), lx = lerp(900, 1150, clamp(lt / 3));
  R.havuz(lx, 480, 820, { kar: .55, isi: .12, renk: '255,222,176', kat: 6, parla: { x: 1540, y: 600, r: 80, a: .2 } }); R.kenarIsik({ katlar: [3, 5], d: 3, r: 900, a: .4 - .15 * gm, x: 1250, y: 330 });
  G_oda(R, t, { pen: { vela: gm, velaRuz: 1 - gm * .7, velaYon: -1 } });
  R.kat(3, .85, .7); D_just(R, { x: G_K.jx, y: 870, boy: G_K.JS, f: 1, poz: 'otur', egim: lerp(.3, -.02, ip), basEgim: lerp(.36, -.14, ip) });   /* çökük oturuştan doğrulur, baş pencereye kalkar */
  for (const [x, yas, boy] of [[760, .7, 430], [840, .6, 446], [915, .8, 420]]) G_dan(R, { yas, x, y: 900, boy, f: 1 });
  G_sehpa(R, t, { sandikIsik: clamp((lt - 4.6) / 1.2) * .6 });
  R.kat(5, 1, .9); G_theo(R, { x: 1560, y: 905, boy: 600, f: -1, t });   /* v2: kemerin dışında */
  G_kayit(R, 1);
}, { gormeyeyim: [1060, 230, 380, 300], imparator: [480, 430, 180, 230] },
  [[0, { x: 960, y: 540, z: 1.0 }], ['@gormeyeyim', { x: 975, y: 540, z: 1.02 }, E.lin], [3.15 / 6.11, { x: 980, y: 540, z: 1.025 }], [3.62 / 6.11, { x: 660, y: 660, z: 1.85 }], ['@imparator', { x: 661, y: 660, z: 1.855 }, E.lin], [1, { x: 668, y: 662, z: 1.9 }]]   /* itme sözcükten ~0,9 sn önce biter */);

// ═══ P084 (343,77; 4,67 sn) yakın, nesne: sehpada kapalı sandık; arkada velası kapalı pencere. `çok`ta sandığın kapağı açılır, motifsiz sikkeler ışık alır (ön);
// `deniz`de pencerenin velası açılır, deniz görünür (arka üst); `gemiler`de pencerede üç gemi ve su ışık alır (arka; P002 ile eşleşir). [K: Savaşlar] ═══
pf('P084', (R, st) => { const t = st.t, co = ey(st, 'cok', .5, E.out2), dn = ey(st, 'deniz', .6, E.out2), gm = ey(st, 'gemiler', .5, E.out2);
  R.havuz(lerp(820, 1300, dn), lerp(640, 420, dn), lerp(700, 1100, dn), { kar: .55, isi: .12, renk: '255,224,180', kat: 6, parla: { x: 800, y: 600, r: 160, a: .3 * co } });
  R.kat(0, .4, 0); R.ton(G_P.rect(-800, -600, 3600, 2400), .32, 1, { kenar: false }); for (let i = 0; i < 3; i++) R.ton(G_P.rect(-300 + i * 640, 40, 600, 760), .38, 1, { kenar: false });
  // donuk düzeltmesi (16 Aralık): `gemiler`den sonra pencerede üç gemi rotalarında (sola, pruva yönüne) yol alır; kamera pencereye doğru itmeyi sürdürür
  G_pencere(R, t, 1120, 60, 1700, 880, { kat: 1, p: .55, vela: 1 - dn, gIsik: gm, pervaz: 20, gemiDx: -.05 * E.io2(clamp((t - E_(st, 'gemiler')) / 2.1)) });
  R.kat(2, .9, .5); R.ton(G_P.rect(-400, 880, 2800, 400), .4, 1, { kw: 4 }); R.ton(G_P.rect(-400, 880, 2800, 18), .52, 1, { kenar: false });   // sehpa yüzü
  // sandık: ön yüz + yatay bantlar + köşe levhaları (dik kayış yok); kapak arka menteşeden kalkar
  R.kat(3, 1, .8); const x0 = 420, x1 = 1180, yt = 640, yb = 900, ky = lerp(0, 330, co), kd = lerp(40, 10, co);
  R.ton(G_P.rect(x0, yt, x1 - x0, yb - yt), .34, 1, { kw: 4 }); for (const y of [yt + 40, yb - 50]) R.ton(G_P.rect(x0 - 6, y, x1 - x0 + 12, 22), .5, 1, { kw: 2 });
  for (const x of [x0, x1 - 60]) R.ton(G_P.rect(x, yt, 60, 60), .5, 1, { kw: 2 });
  if (co > 0) { R.ton(G_P.poly([[x0 + 20, yt], [x1 - 20, yt], [x1 - 60, yt - 34], [x0 + 60, yt - 34]]), .14, 1, { kenar: false });   // açık ağız (iç gölge)
    const r = rng(8); for (let i = 0; i < 26; i++) { const cx = lerp(x0 + 70, x1 - 70, r()), cy = yt - 8 - r() * 26 * co; R.okre(G_P.ell(cx, cy, 26, 9, (r() - .5) * .3)); if (r() < .4) G_ust(R, G_P.ell(cx - 6, cy - 2, 7, 2.5), 'rgb(236,214,160)', co); } }
  { const ky2 = lerp(0, 230, co), bk = yt - 34; if (co > .02) { R.ton(G_P.poly([[x0 + 40, bk], [x1 - 40, bk], [x1 - 50, bk - ky2], [x0 + 50, bk - ky2]]), .44, 1, { kw: 3 }); R.ton(G_P.poly([[x0 + 64, bk - 14], [x1 - 64, bk - 14], [x1 - 70, bk - ky2 + 14], [x0 + 70, bk - ky2 + 14]]), .36, 1, { kenar: false }); }   // açık kapak: arka menteşeden dik kalkar, iç yüzü görünür
    else { R.ton(G_P.poly([[x0 - 10, yt + 2], [x1 + 10, yt + 2], [x1 - 40, yt - 40], [x0 + 40, yt - 40]]), .3, 1, { kw: 3 }); R.ton(G_P.rect(lerp(x0, x1, .45), yt - 18, 70, 22), .5, 1, { kw: 2 }); } }   // kapalı kapak + kilit dili
  G_kayit(R, 1);
}, { cok: [440, 420, 720, 260], deniz: [1150, 100, 520, 520], gemiler: [1200, 330, 440, 420] },
  [[0, { x: 920, y: 540, z: 1.0 }], ['@cok-0.3', { x: 925, y: 540, z: 1.008 }], ['@deniz-0.35', { x: 945, y: 535, z: 1.03 }], ['@gemiler', { x: 952, y: 532, z: 1.04 }, E.lin], [1, { x: 1015, y: 515, z: 1.15 }, E.lin]]);

// ═══ P085 (348,44; 5,38 sn) geniş: düşünce imgesi (soluk kâğıt): açık denizde gemi, yelken şişkin. `sonra`da gemi uzak kıyıya varır, diademsiz, yanda yamuk tablionlu tek küçük figür
// kıyıya iner ve yürür; `kurtuluşu`nda yelken iner (üst); `ölüme`de bir dalga kumdaki ayak izlerini siler (beden ve gölge yok; figür kadrajdan çıkmıştır). [K: Savaşlar] ═══
pf('P085', (R, st) => { const t = st.t, lt = t - st.at, S0 = E_(st, 'sonra') - st.at, so = ey(st, 'sonra', .5, E.out2), ku = ey(st, 'kurtulusu', .5, E.out2), ol = ey(st, 'olume', .9, E.out2);
  R.palet('krem'); R.havuz(960, 480, 1400, { kar: .22, isi: .05, renk: '255,240,214', kat: 7 });
  R.kat(0, .4, 0); R.tonGrad(G_P.rect(-800, -600, 3600, 1260), .92, .84, -100, 600); R.sis(.3, '238,230,210');
  R.kat(1, .6, .3); R.tonGrad(G_P.rect(-800, 600, 3600, 900), .74, .66, 600, 1100); for (let i = 0; i < 9; i++) R.cizgi(G_P.sp(Array.from({ length: 12 }, (_, j) => [-400 + j * 260, 640 + i * 46 + i * i * 3 + Math.sin(j * 1.3 + t * 1.2 + i) * 6]), false, .8), 2, .6, .5); R.sis(.35, '238,230,210');
  // uzak kıyı (sol): alçak kumsal + tepe
  R.kat(2, .8, .3); const kiyi = G_P.sp([[-400, 760], [380, 740], [640, 790], [820, 860], [980, 1100], [-400, 1100]], true, .8); R.ton(kiyi, .8, 1, { kw: 3 }); R.ton(G_P.sp([[-400, 760], [-100, 640], [200, 680], [380, 740]], true, .8), .62, 1, { kw: 3 });
  // ayak izleri (figür geçtikçe belirir; dalga geçince silinir)
  const izler = []; for (let i = 0; i < 9; i++) izler.push([700 - i * 60, 880 + (i % 2) * 14 - i * 6]);
  const fu = clamp((lt - S0 - .35) / 1.75), fx = lerp(720, -160, fu), dalX = lerp(760, -300, ol);
  // donuk düzeltmesi (16 Aralık): izleri sildikten sonra dalga denize geri çekilir (izler silik kalır: silme sınırı dalX'in ileri ucu); çizilen dalga dXc
  const O0 = E_(st, 'olume') - st.at, gc = E.io2(clamp((lt - O0 - .9) / 1.5)), dXc = lerp(dalX, 860, gc);
  for (const [x, y] of izler) if (x > fx && x < dalX - 40) R.ton(G_P.ell(x, y, 11, 4.5), .6, .8, { kenar: false });
  if (ol > 0) { const dalX = dXc, dl = G_P.sp([[dalX + 900, 820], [dalX + 200, 836], [dalX + 20, 858], [dalX - 50, 900], [dalX, 948], [dalX + 200, 968], [dalX + 900, 990]], true, .8); R.ton(dl, .7, .95, { kenar: false });   // dalga dili: kıyıya yatay yayılır
    for (let i = 0; i < 3; i++) R.cizgi(G_P.sp([[dalX + 700, 840 + i * 40], [dalX + 120 + i * 30, 852 + i * 40], [dalX - 30 + i * 20, 900 + i * 18]], false, .8), 3, .9, .9); }
  R.sis(.3, '238,230,210');
  // gemi: açık denizden kıyıya; `sonra`da burun kumsala değer
  R.kat(3, .9, .4); const gx = lt < S0 ? lerp(1260, 1200, lt / Math.max(.1, S0)) : lerp(1200, 980, so);
  G_gemi(R, gx, 830, 70, lt < S0 ? t : st.at + S0 + so * .5 + Math.max(0, lt - S0 - .5) * .8, {   /* karaya oturan gemi dalgada yavaşça yalpalamayı sürdürür */ f: -1, yelken: 1 - ku, pay: 3, iskele: so, iskeleX: 180, iskeleL: 240, v: .5, suV: .62, yelkenRenk: 'rgb(184,166,134)' });
  if (lt > S0 + .25) { const w = G_yuru(760, -160, fu, 150); D_just(R, { ...w, y: 885 - fu * 70, boy: 150, f: -1, sapka: null }); }
  R.sis(.24, '238,230,210');
  G_kayit(R, 1);
}, { sonra: [820, 640, 440, 280], kurtulusu: [800, 470, 360, 220], olume: [200, 820, 640, 180] },
  [[0, { x: 1000, y: 560, z: 1.04 }], ['@sonra', { x: 980, y: 560, z: 1.04 }, E.lin], ['@olume', { x: 900, y: 560, z: 1.04 }, E.lin], [1, { x: 830, y: 572, z: 1.1 }, E.lin]]);

// ═══ P086 (353,82; 6,85 sn) orta: söz doruğu. Theodora diz üstü, 3/4 siluet; arkasında mermer duvar, solda pencere ve vela, manto kenarı rüzgârla kıpırdıyor.
// vela plan başında yavaşça açılır (gelince çapası atıldı); `söze`de soldaki danışman bir adım geri çekilir (sol alt); `kefendir`de ters durak: vela ve manto kenarı durur,
// oda bir kademe kararır, ışık soğur; yalnız omuz hattı ve manto kenarının çapraz yayı aydınlık. Durak sessizlik boyunca; toz zerresi ve çok yavaş itme sürer. Mor tam değer. [K: Savaşlar] ═══
pf('P086', (R, st) => { const t = st.t, lt = t - st.at, K = E_(st, 'kefendir'), k = ey(st, 'kefendir', .35, E.out2), tt = Math.min(t, K), so = ey(st, 'soze', .6, E.out2), ve = E.io2(clamp(lt / 1.1));
  const renk = G_rgb([255, 222, 176], [206, 218, 236], k), k2 = clamp((t - K - .35) / 2.2);   /* durakta ışık yavaşça soğumayı sürdürür (donuk değil) */
  R.havuz(lerp(820, 880, ve) + 30 * k2, 420, lerp(760, 600, k) - 70 * k2, { kar: lerp(.5, .74, k) + .06 * k2, isi: lerp(.12, .07, k), renk, kat: 6 });
  R.kenarIsik({ katlar: [3], d: lerp(3, 4, k), r: lerp(1000, 760, k), a: lerp(.5, .85, k), x: 420, y: 620, renk });
  R.kat(0, .5, 0); BIZANS.oda(R, tt, { zy: 1320, tohum: 4 });
  G_pencere(R, tt, 230, 60, 720, 1060, { kat: 1, p: .55, vela: lerp(.8, .25, ve), velaRuz: 1, pervaz: 18, gemiDx: .3, gemiS: .6 }); R.kat(1, .55); R.sis(.42, '214,200,176');   /* v4: gemiler uzaklık tonunda ve sağa kayık: danışmanın siluetine değmez */
  // toz zerreleri (pencere ışığında; durakta da sürer: en küçük canlılık)
  R.kat(2, .7, 0); { const r = rng(31); for (let i = 0; i < 26; i++) { const u = (r() + t * (.012 + r() * .01)) % 1, x = 300 + r() * 520 + Math.sin(t * .4 + i) * 14, y = lerp(980, 160, u); R.ton(G_P.ell(x, y, 3.2, 3.2), .95, .75 * Math.sin(u * Math.PI), { kenar: false }); } }
  R.kat(3, 1, .9); G_dan(R, { yas: .66, x: lerp(300, 170, so), y: 1560, boy: 1100, f: 1, poz: so > 0 && so < 1 ? 'yuru' : 'dur', faz: -so * .3, go: Math.sin(so * Math.PI) * .6, basEgim: .06 });
  G_theo(R, { x: 1080, y: 1500, boy: 1180, f: -1, basEgim: .02, t: tt });
  G_kayit(R, 1);
}, { soze: [60, 500, 420, 520], kefendir: [700, 360, 760, 640] },
  [[0, { x: 960, y: 560, z: 1.0 }], ['@soze-0.35', { x: 966, y: 560, z: 1.012 }], ['@kefendir-0.5', { x: 974, y: 560, z: 1.026 }], ['@kefendir', { x: 975, y: 560, z: 1.028 }, E.lin], [1, { x: 990, y: 556, z: 1.07 }, E.lin]]);

// ═══ P087 (360,67; 4,26 sn) geniş: oda; danışmanlar pencerenin önünde. `sözlerden`de pencereden tahta doğru geri yürürler (sol); `cesaret`te tahtın önünde ayakta duran Jüstinyen bir adım öne (orta;
// Ön sınama 5 yedeği: kalkış yok). Theodora pencerenin yanında, kıpırtısız; jest yok. [K: Savaşlar] (anlatım: Prokopios'a göre) ═══
pf('P087', (R, st) => { const t = st.t, sz = ey(st, 'sozlerden', 1.0, E.out2), ce = ey(st, 'cesaret', .6, E.out2);
  R.havuz(1150, 480, 820, { kar: .5, isi: .12, renk: '255,222,176', kat: 6 }); R.kenarIsik({ katlar: [3, 5], d: 3, r: 900, a: .4, x: 1250, y: 330 });
  G_oda(R, t, { pen: {} });
  R.kat(3, .85, .7);
  for (const [i, [a, b, yas, boy]] of [[1080, 800, .62, 440], [1140, 870, .76, 424], [1200, 940, .66, 446], [1250, 1010, .82, 420]].entries()) { const w = G_yuru(a, b, clamp(sz * 1.1 - i * .06), boy); G_dan(R, { yas, ...w, y: 900, boy, f: w.poz === 'yuru' ? -1 : (sz > .5 ? -1 : 1) }); }
  { const w = G_yuru(640, 720, ce, 440); D_just(R, { ...w, y: 905, boy: 440, f: 1 }); }
  G_sehpa(R, t);
  R.kat(5, 1, .9); G_theo(R, { x: 1580, y: 905, boy: 600, f: -1, t });   /* v2: kemerin dışında */
  G_kayit(R, 1);
}, { sozlerden: [740, 420, 560, 500], cesaret: [560, 380, 260, 540] },
  [[0, { x: 960, y: 540, z: 1.04 }], ['@sozlerden-0.35', { x: 958, y: 540, z: 1.03 }], ['@cesaret-0.5', { x: 952, y: 542, z: 1.0 }], ['@cesaret', { x: 951, y: 542, z: .998 }, E.lin], [1, { x: 948, y: 543, z: .985 }]]);

// ═══ P088 (364,93; 3,47 sn) ayrıntı: sehpadaki kâğıt harita (şehir planı: yarımada, Hipodrom, saray; yazı yok), kandil ışığı kayıyor; kenarda gemi ve iki asker kesiği.
// `kaçışı`nda gemi kesiği haritanın kenarına kayar (sol); `saldırıyı`da iki asker kesiği (tüylü miğfer, konik miğfer) Hipodrom planının üstüne kayar (orta). Kayıt plan sonunda kalkar ═══
function G_konik(R, o) { const k = D_kisi(R, { cins: 'e', yas: .4, donem: '532', ...o }), [bx, by] = k.bas, r = k.boy * .066, f = o.f || 1;   // ikinci komutan: sorguçsuz konik miğfer + düz yüzlü yuvarlak kalkan
  R.koyu(G_P.poly([[bx - r * 1.1, by - r * .05], [bx - r * .2 * f, by - r * 1.9], [bx + r * 1.1, by - r * .05]]), { pay: 3 });
  D_kalkan(R, k.omuz[0] + f * k.boy * .08, k.omuz[1] + k.boy * .2, k.boy * .13); return k; }
pf('P088', (R, st) => { const t = st.t, lt = t - st.at, kc = ey(st, 'kacisi', .6, E.out2), sd = ey(st, 'saldiriyi', .7, E.out2), lx = 960 + 260 * Math.sin(lt * .5 - .6), ka = 1 - clamp((lt - (st.F.sure - 1.0)) / .7);
  R.havuz(lx, 420, 1000, { kar: .5, isi: .14, renk: '255,214,150', kat: 6, parla: { x: lx, y: 120, r: 120, a: .15 } });
  R.kat(0, .5, 0); R.ton(G_P.rect(-800, -600, 3600, 2400), .26, 1, { kenar: false }); for (let i = 0; i < 8; i++) R.cizgi(G_P.poly([[-800, 100 + i * 130], [2800, 110 + i * 130]], false), 2, .2, .5);
  // harita kâğıdı (açık): deniz ton, yarımada, kara surlar yok; Hipodrom U'su ve saray blokları
  R.kat(1, .8, .5); const hk = G_P.poly([[300, 150], [1640, 170], [1660, 930], [280, 912]]); R.ton(hk, .86, 1, { kw: 5 });
  R.klipYol(hk); R.ton(G_P.rect(200, 100, 1600, 900), .56, 1, { kenar: false });   // deniz (Marmara, Haliç, Boğaz): koyu
  { const r = rng(88); for (let i = 0; i < 46; i++) { const x = 320 + r() * 1300, y = 170 + r() * 740; R.cizgi(G_P.sp([[x, y], [x + 16, y - 4], [x + 32, y]], false, .8), 1.8, .46, .5); } }
  // v2 (Neon): H'nin P107 haritasıyla aynı yön: kara surları batıda (solda), yarımadanın ucu doğuda (sağda); üstte Haliç ve karşı kıyı, sağda Boğaz ve Asya kıyısı
  R.ton(G_P.sp([[1000, 150], [1660, 150], [1660, 290], [1450, 320], [1250, 270], [1100, 215]], true, .6), .74, 1, { kw: 3 });   // karşı kıyı
  R.ton(G_P.sp([[1575, 400], [1680, 380], [1680, 950], [1560, 950], [1590, 700]], true, .6), .74, 1, { kw: 3 });   // Asya kıyısı
  const yar = G_P.sp([[280, 250], [520, 270], [760, 320], [1000, 345], [1200, 385], [1380, 420], [1490, 480], [1460, 545], [1300, 615], [1060, 685], [780, 735], [520, 775], [280, 780]], true, .5);
  R.ton(yar, .8, 1, { kw: 4 });
  R.cizgi(G_P.sp([[340, 258], [322, 420], [330, 600], [345, 776]], false, .7), 16, .3, 1); for (let i = 0; i < 6; i++) { const u = i / 5, y = lerp(270, 760, u), x = 332 + 8 * Math.sin(u * 3); R.ton(G_P.rect(x - 15, y - 15, 30, 30), .3, 1, { kw: 2 }); }   // kara surları: kalın kuleli bant
  R.ton(G_P.P(q => { q.moveTo(1080, 500); q.lineTo(1250, 500); q.arc(1250, 540, 40, -Math.PI / 2, Math.PI / 2); q.lineTo(1080, 580); q.closePath(); }), .5, 1, { kw: 3 }); R.ton(G_P.rect(1105, 536, 150, 8), .36, 1, { kenar: false });   // Hipodrom (doğu ucunda) + spina
  for (const [x, y, w, h] of [[1170, 600, 70, 40], [1260, 590, 60, 46]]) R.ton(G_P.rect(x, y, w, h), .62, 1, { kw: 2 });   // saray blokları
  R.klipBitir();
  // kesikler (kâğıttan; masaya düşen küçük gölgeyle)
  R.kat(3, 1, .7); { const gx = lerp(1250, 520, kc), gy = lerp(760, 870, kc); G_gemi(R, gx, gy, 34, t, { f: -1, pay: 3, su: false, yelken: 1 }); }
  E_belisarius(R, { x: lerp(1560, 1140, sd), y: lerp(1000, 590, sd), boy: 190, f: -1, t });
  G_konik(R, { x: lerp(1640, 1220, clamp(sd * 1.1 - .08)), y: lerp(1010, 600, clamp(sd * 1.1 - .08)), boy: 184, f: -1 });
  G_kayit(R, ka);
}, { kacisi: [800, 640, 560, 220], saldiriyi: [1080, 380, 560, 360] },
  [[0, { x: 960, y: 540, z: 1.04 }], ['@kacisi-0.3', { x: 962, y: 540, z: 1.05 }], ['@saldiriyi-0.35', { x: 966, y: 540, z: 1.07 }], [1, { x: 970, y: 540, z: 1.1 }]]);

// ═══ P089 (368,40; 3,12 sn) orta: saray dehlizi; başı açık, uzun cübbeli hadım (sakalsız, belde kese yok), göğüs hizasında yen ağızları arasında tek kese. Yan nişte kandil, ışığı dalgalanıyor,
// gölgesi duvarda (kronikçiye çapası atıldı: dalga sürekli). `saraydan`da yan kapıdan dışarı yürür (sağ). [K: kronikçi] anlatım, çerçevesiz ═══
const G_HAD = { cins: 'e', yas: .44, donem: '532', sac: 'kisa', kolCik: 1 };
const G_keseYer = (k, f = 1) => [k.omuz[0] + f * k.boy * .13, k.omuz[1] + k.boy * .2];   // kesenin yeri: yen ağzının önü, göğüs hizası (bel değil)
function G_kese(R, x, y, s, acik = 0) {   // tek kese (koyu deri, okre bağ); acik: ağız gevşer, içindeki sikkeler okre parlar
  R.koyu(G_P.sp([[x - s * .5, y - s * .2], [x - s * .62, y + s * .3], [x - s * .3, y + s * .58], [x + s * .3, y + s * .58], [x + s * .62, y + s * .3], [x + s * .5, y - s * .2], [x + s * .2, y - s * .34], [x - s * .2, y - s * .34]], true, .8), { pay: 3 });
  G_ust(R, G_P.ell(x, y - s * .3, s * (.24 + .18 * acik), s * (.07 + .07 * acik)), acik > .05 ? 'rgb(196,158,88)' : G_OKRE);
  if (acik > .05) for (let i = 0; i < 5; i++) R.okre(G_P.ell(x + (i - 2) * s * .11, y - s * (.36 + .05 * (i % 2)) - acik * s * .05, s * .07, s * .03)); }
pf('P089', (R, st) => { const t = st.t, sr = ey(st, 'saraydan', 1.0, E.out2), fl = .5 + .5 * Math.sin(t * 9) * Math.sin(t * 3.7);
  const hx = lerp(860, 1530, sr);
  R.havuz(380, 560, 900, { kar: .62, isi: .12 + .04 * fl, renk: '255,206,140', kat: 6, parla: { x: 380, y: 560, r: 90, a: .35 + .1 * fl } }); R.kenarIsik({ katlar: [3], d: 3, r: 900, a: .5, x: 380, y: 560 });
  R.kat(0, .7, 0); R.ton(G_P.rect(-800, -600, 3600, 1560), .5, 1, { kenar: false }); for (let i = 0; i < 7; i++) R.ton(G_P.rect(-800, 100 + i * 120, 3600, 4), .44, 1, { kenar: false });
  R.ton(G_P.rect(-800, 940, 3600, 700), .38, 1, { kenar: false }); for (let i = 0; i < 6; i++) R.cizgi(G_P.poly([[-800, 960 + i * 34], [2800, 960 + i * 34]], false), 2, .3, .5);
  // yan niş + kandil (nişin dibinde; asılı değil)
  R.ton(G_P.P(q => { q.moveTo(280, 640); q.lineTo(280, 470); q.arc(380, 470, 100, Math.PI, 0); q.lineTo(480, 640); q.closePath(); }), .22, 1, { kw: 3 }); R.ton(G_P.rect(260, 640, 240, 20), .5, 1, { kw: 2 });
  R.ton(G_P.P(q => { q.ellipse(380, 626, 34, 12, 0, 0, TAU); q.moveTo(402, 622); q.lineTo(434, 610); q.lineTo(422, 628); }), .34, 1, { kw: 2 }); R.ates(G_P.ell(429, 596, 9, 15 + fl * 3, .25), .75, { a: .85 });
  // yan kapı (sağ): kemerli açıklık, içi karanlık (kanat yok)
  R.ton(G_P.P(q => { q.moveTo(1460, 950); q.lineTo(1460, 420); q.arc(1580, 420, 120, Math.PI, 0); q.lineTo(1700, 950); q.closePath(); }), .1, 1, { kw: 4 });
  // gölge duvarda (kandil ışığından; titrer)
  { const gk = KISI.yap({ ...G_HAD, x: hx, y: 950, boy: 520, f: 1, poz: sr > 0 && sr < 1 ? 'yuru' : 'dur', faz: (hx - 860) / 416 }), g = R.g(), m = new DOMMatrix().translate(hx + 60 + fl * 5, 950).scale(1.12, 1.04).translate(-hx, -950); g.save(); g.globalAlpha = .13 + .04 * fl; g.fillStyle = 'rgb(20,12,8)'; g.filter = 'blur(12px)';   /* gölge figüre yakın ve yumuşak: ikinci kişi/hayalet okunmasın */ for (const p of gk.koyu.l) g.fill(yolMat(p, m)); g.restore(); }
  R.kat(3, 1, .8); { const w = G_yuru(860, 1530, sr, 520); const k = D_kisi(R, { ...G_HAD, ...w, y: 950, boy: 520, f: 1 }), [ex, ey2] = G_keseYer(k, 1); G_kese(R, ex, ey2, 44, 0); }
  R.kat(5, 1, .6); R.ton(G_P.P(q => { q.moveTo(1700, 950); q.lineTo(1700, 300); q.lineTo(2200, 300); q.lineTo(2200, 1100); q.lineTo(1700, 1100); q.closePath(); }), .3, 1, { kw: 3 });   // kapının sağ duvarı (önde: figür kapıya girince örter)
}, { saraydan: [820, 420, 420, 560] },
  [[0, { x: 900, y: 600, z: 1.0 }], ['@saraydan-0.4', { x: 920, y: 600, z: 1.02 }], ['@saraydan', { x: 921, y: 600, z: 1.021 }, E.lin], [1, { x: 1100, y: 600, z: 1.04 }]]);

// ═══ P090 (371,52; 5,80 sn) geniş: önde hadım ve düz koyu flamalı Mavi figürler; arkada örgü desenli tribün kâğıdı (açık ve koyu iki şerit birbirine örülmüş: ittifak).
// `altın`da kesenin ağzı açılır, sikkelerin okre ışığı Mavi figürlerin üstüne vurur (ön); `Beş`te Mavi kümede baş dalgası geçer (orta); `çatlıyor`da örgünün ortasından bir yırtık iner, şeritler ayrılır (üst). [K: kronikçi] ═══
function G_orgu(R, t, y0, h, ay) {   // v5: iki takımın kolu birbirine sarılı kalın burma (DNA sarmalı değil: genlik küçük, kollar kalın, kesişmede bağ ya da basamak çizgisi yok).
  // Mavi kol koyu (Mavilerin koyu flama tonu .24), Yeşil kol açık krem (Yeşillerin açık flama tonu .8). ay: ayrılma 0..1 (kollar açılır, düzleşir; `çatlıyor`)
  const cy = y0 + h / 2, A = h * .16 * (1 - ay * .85), k = TAU / 260, w = h * .46, P = (sg, x0, x1) => { const q = []; for (let x = x0; x <= x1; x += 10) q.push([x, cy + sg * (A * Math.sin(x * k + t * .15) - ay * h * .55)]); return G_P.poly(q, false); };
  R.cizgi(P(-1, -300, 2300), w + 5, .16, 1); R.cizgi(P(-1, -300, 2300), w, .24, 1);   // Mavi kol (koyu)
  R.cizgi(P(1, -300, 2300), w + 5, .5, 1); R.cizgi(P(1, -300, 2300), w, .8, 1); }   // Yeşil kol (açık krem); tek kat üstte, ara bağ yok
pf('P090', (R, st) => { const t = st.t, al = ey(st, 'altin', .5, E.out2), B = E_(st, 'bes'), bd = t > B ? Math.exp(-(t - B) * 1.6) * clamp((t - B) / .12) : 0, ca = ey(st, 'catliyor', .7, E.out2);
  R.havuz(820, 560, 1200, { kar: .45, isi: .1, renk: '255,222,170', kat: 6, parla: { x: 560, y: 610, r: 140, a: .45 * al } });
  R.kenarIsik({ katlar: [3], d: 3, r: 820, a: .8 * al, x: 560, y: 620, renk: '226,184,110' });
  R.kat(0, .4, 0); R.tonGrad(G_P.rect(-800, -600, 3600, 1000), .62, .74, -200, 400); R.ton(G_P.rect(-800, 700, 3600, 1000), .4, 1, { kenar: false });
  // tribün kâğıdı: kademeler + örgü bant (çatlıyor: ortadan yırtık iner, şeritler ayrılır)
  R.kat(1, .6, .4); R.ton(G_P.rect(-800, 160, 3600, 560), .5, 1, { kw: 4 }); for (let k = 0; k < 5; k++) R.ton(G_P.rect(-800, 520 + k * 40, 3600, 8), .42, 1, { kenar: false });
  if (ca > 0) { const xm = 960, yr = 190 + 280 * ca, r = rng(5), ag = 36 * ca, ken = []; for (let y = 180; y <= yr; y += 18) ken.push([xm + (r() - .5) * 8, y]);   /* yırtık: yukarıdan inen dar kama; iki yarı yana çekilir (çizgi ya da çubuk eklenmez) */
    const solK = G_P.poly([[-900, 0], ...ken.map(([x, y]) => [x - ag * (1 - (y - 180) / (yr - 180 + 1)), y]), [xm, yr], [xm, 1000], [-900, 1000]]), sagK = G_P.poly([[2900, 0], ...ken.map(([x, y]) => [x + ag * (1 - (y - 180) / (yr - 180 + 1)), y]), [xm, yr], [xm, 1000], [2900, 1000]]);
    R.klipYol(solK); G_orgu(R, t, 220, 200, ca); R.klipBitir(); R.klipYol(sagK); G_orgu(R, t, 220, 200, ca); R.klipBitir(); }
  else G_orgu(R, t, 220, 200, 0);
  R.sis(.18, '214,200,176');
  // Mavi küme (koyu, düz uçlu koyu flamalar; çizgi yok)
  R.kat(3, .9, .6); F_kume(R, { y: 900, x0: 820, x1: 2200, s: 34, tohum: 140, t, dalga: lerp(.15, 1.4, bd), burun: .6, hedef: 560 });
  for (const [x, L, a] of [[1120, 250, -.34], [1450, 270, -.24], [1780, 240, -.38]]) E_flama(R, x, 760, L, a, 'koyu', t, 1, { faz: x * .01, w: 5 });   /* direkler aynı yöne eğik: kesişme yok */
  R.kat(5, 1, .8); { const k = D_kisi(R, { ...G_HAD, x: 520, y: 1040, boy: 720, f: 1, basEgim: .04 }), [ex, ey2] = G_keseYer(k, 1); G_kese(R, ex, ey2, 60, al);
    // v2 (üç izleyici: "hiçbir şey el değiştirmiyor"): `dağıtıyor`da üç sikke keseden öndeki Mavi figürlere geçer (yay çizerek; el yok), konduğu yerde okre parıltı kalır
    const D = ((window.WORDS || []).find(w => w.s > st.F.bas && w.s < st.F.bas + st.F.sure && katla(w.w).startsWith('dagit')) || { s: E_(st, 'altin') + .4 }).s;
    for (const [i, [tx, ty]] of [[900, 790], [1000, 772], [1110, 792]].entries()) { const u = clamp((fT(t) - D - i * .1) / .45); if (u <= 0) continue; const e = E.out2(u), x = lerp(ex + 10, tx, e), y = lerp(ey2 - 30, ty, e) - 150 * Math.sin(e * Math.PI), rx = 13 * (u < 1 ? .35 + .65 * Math.abs(Math.cos(u * 9 + i)) : 1);
      R.okre(G_P.ell(x, y, rx * 1.4, 18)); if (u >= 1) G_ust(R, G_P.ell(x - 4, y - 4, 6, 4), 'rgb(240,220,170)', .9); } }
}, { altin: [440, 480, 300, 260], bes: [1100, 600, 700, 300], catliyor: [820, 200, 280, 280] },
  [[0, { x: 980, y: 560, z: 1.1 }], ['@altin-0.35', { x: 975, y: 560, z: 1.08 }], ['@bes-0.35', { x: 968, y: 558, z: 1.05 }], ['@catliyor-0.4', { x: 962, y: 556, z: 1.03 }], ['@catliyor', { x: 961, y: 556, z: 1.028 }, E.lin], [1, { x: 958, y: 555, z: 1.01 }]]);
